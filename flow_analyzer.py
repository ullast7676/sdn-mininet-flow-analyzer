from pox.core import core
from pox.lib.util import dpidToStr
import pox.openflow.libopenflow_01 as of
from pox.lib.addresses import IPAddr, EthAddr

log = core.getLogger()

class FlowAnalyzer(object):
    def __init__(self):
        core.openflow.addListeners(self)
        self.mac_to_port = {}
        log.info("Flow Analyzer Controller Started")

    def _handle_ConnectionUp(self, event):
        log.info("Switch %s connected" % dpidToStr(event.dpid))
        self.install_default_rules(event)

    def install_default_rules(self, event):
        # Block traffic from h1 to h3 (firewall rule)
        msg = of.ofp_flow_mod()
        msg.priority = 200
        msg.match.dl_type = 0x0800
        msg.match.nw_src = IPAddr("10.0.0.1")
        msg.match.nw_dst = IPAddr("10.0.0.3")
        msg.actions = []  # drop
        event.connection.send(msg)
        log.info("Installed BLOCK rule: h1 -> h3")

        # Allow all ARP
        msg2 = of.ofp_flow_mod()
        msg2.priority = 100
        msg2.match.dl_type = 0x0806
        msg2.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
        event.connection.send(msg2)
        log.info("Installed ALLOW rule: ARP flood")

    def _handle_PacketIn(self, event):
        packet = event.parsed
        dpid = event.dpid
        in_port = event.port

        if dpid not in self.mac_to_port:
            self.mac_to_port[dpid] = {}

        self.mac_to_port[dpid][packet.src] = in_port
        log.info("Switch %s: learned %s on port %s" % (
            dpidToStr(dpid), packet.src, in_port))

        if packet.dst in self.mac_to_port[dpid]:
            out_port = self.mac_to_port[dpid][packet.dst]
            msg = of.ofp_flow_mod()
            msg.priority = 100
            msg.match.dl_src = packet.src
            msg.match.dl_dst = packet.dst
            msg.idle_timeout = 30
            msg.hard_timeout = 60
            msg.actions.append(of.ofp_action_output(port=out_port))
            event.connection.send(msg)
            log.info("Switch %s: installed flow %s -> %s out port %s" % (
                dpidToStr(dpid), packet.src, packet.dst, out_port))
        else:
            msg = of.ofp_flow_mod()
            msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
            event.connection.send(msg)

def launch():
    core.registerNew(FlowAnalyzer)
