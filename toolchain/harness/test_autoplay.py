#!/usr/bin/env python3
"""Tests of autoplay.py's decisions: the routine orders and the reasons to stop.

usage: test_autoplay.py [records.json]     (default PLAYRECORDS or /root/play/records.json)
Constructed states test each rule; if g10's states of turns 168 and 169 are present (the turn Athens fell to Leonidas
while the scratch loop of the time ended turns), they are replayed: the loop must stop there.
"""
import copy, json, os, sys, unittest

H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import autoplay as A
import play_screens as P

REC = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1].endswith('.json') else os.environ.get('PLAYRECORDS', '/root/play/records.json')
R = P.Rules(REC)

VIEW_COMBAT = """TURN 169 year -1865  seat P2 GREECE
CITIES
  16385 TXT_KEY_CITY_NAME_KNOSSOS (55,28) pop5
EVENTS
T168 combat at (63,23): P17 JAVELINEER 65538 beat own WARRIOR 229388 (winner hp 100)
"""
VIEW_WAR = "TURN 261\nEVENTS\nT261 WAR: team 2 declared war on team 18\n"
VIEW_QUIET = "TURN 200\nCITIES\n  1 X (1,1)\n"

DIPLO = """== P6 HOLY_ROMAN (RAGNAR, AGGRESSIVE, SEAFARING) team 6
  peace  willing to talk: True
  techs they have, we lack: NATUROPATHY[OK], MONARCHY[ATTITUDE], MATHEMATICS[OK], IRON_WORKING[no]
  techs we have, they lack: GREEK[no], ALPHABET, ARCHERY
== P17 GREECE (LEONIDAS) team 17
  AT WAR  willing to talk: True
  techs they have, we lack: SEAFARING[OK]
  techs we have, they lack: ALPHABET
"""


def state(cities=1, gold=100, rate=5, units=(), events=''):
    return dict(game=dict(turn=200, seat=2), me=dict(gold=gold, goldRate=rate, researchRate=50),
                cities=[dict(id=i, name=f'TXT_KEY_CITY_NAME_C{i}', x=i, y=i, queue=[{'item': 'X'}], canBuild=[], canTrain=[]) for i in range(cities)],
                units=list(units), events=events, players=[], foreignUnits=[], foreignCities=[])


class Events(unittest.TestCase):
    def test_view_events(self):
        self.assertIn('combat at (63,23)', A.view_events(VIEW_COMBAT))
        self.assertIn('declared war', A.view_events(VIEW_WAR))
        self.assertEqual(A.view_events(VIEW_QUIET), '')

    def test_stop_on_combat_in_view(self):
        G = {'goals': {}}
        why = A.stop_reasons(R, state(), state(), None, G, None, VIEW_COMBAT)
        self.assertTrue(any('combat' in w for w in why), why)

    def test_stop_on_war_in_state_events(self):
        G = {'goals': {}}
        why = A.stop_reasons(R, state(), state(events='T261 WAR: team 2 declared war on team 18\n'), None, G)
        self.assertTrue(why)

    def test_quiet_turn(self):
        self.assertEqual(A.stop_reasons(R, state(), state(), None, {'goals': {}}, [], VIEW_QUIET), [])


class Rules(unittest.TestCase):
    def test_city_count(self):
        why = A.stop_reasons(R, state(cities=8), state(cities=7), None, {'goals': {}})
        self.assertTrue(any('cities 8 -> 7' in w for w in why), why)

    def test_gold_runway(self):
        self.assertTrue(A.stop_reasons(R, state(), state(gold=50, rate=-10), None, {'goals': {}}))
        self.assertFalse(A.stop_reasons(R, state(), state(gold=500, rate=-10), None, {'goals': {}}))

    def test_goal_reached_and_forgotten(self):
        G = {'goals': {'7': [3, 4]}}
        u = dict(id=7, type='UNIT_WARRIOR', x=3, y=4, canMove=True)
        why = A.stop_reasons(R, state(), state(units=[u]), None, G)
        self.assertTrue(any('reached' in w for w in why)); self.assertEqual(G['goals'], {})

    def test_defence(self):
        c = dict(name='TXT_KEY_CITY_NAME_PERGAMON')
        self.assertTrue(A.stop_reasons(R, state(), state(), None, {'goals': {}}, [(c, 1, [1, 2], [], 0.3, ('UNIT_SPEARMAN', 2))]))
        self.assertFalse(A.stop_reasons(R, state(), state(), None, {'goals': {}}, [(c, 1, [1], [], 0.01, None)]))
        self.assertFalse(A.stop_reasons(R, state(), state(), None, {'goals': {}}, [(c, 3, [1], [], 0.9, None)]))   # 3 turns: shown, not a stop


class Idle(unittest.TestCase):
    def test_idle_workboat_stops_worker_does_not(self):
        boat = dict(id=5, type='UNIT_WORKBOAT', x=1, y=1, canMove=True, activity='AWAKE')
        work = dict(id=6, type='UNIT_WORKER', x=1, y=1, canMove=True, activity='AWAKE')
        why = A.stop_reasons(R, state(), state(units=[boat, work]), None, {'goals': {}})
        self.assertEqual([w for w in why if w.startswith('idle')], ['idle: 5 WORKBOAT (1,1)'])
        busy = dict(boat, mission='MISSION_BUILD')
        self.assertFalse(A.stop_reasons(R, state(), state(units=[busy]), None, {'goals': {}}))


class Techs(unittest.TestCase):
    def test_new_tech_stops(self):
        a, b = state(), state()
        a['me']['techs'] = ['TECH_HUNTING']; b['me']['techs'] = ['TECH_HUNTING', 'TECH_SLAVERY']
        self.assertIn('new tech: SLAVERY', A.stop_reasons(R, a, b, None, {'goals': {}}))
        self.assertFalse(A.stop_reasons(R, a, a, None, {'goals': {}}))


class Orders(unittest.TestCase):
    def test_queue_skips_palace_and_slave_market(self):
        S = state()
        S['cities'][0]['queue'] = []
        S['cities'][0]['canBuild'] = [dict(type='BUILDING_PALACE', turns=1), dict(type='BUILDING_SLAVE_MARKET', turns=2), dict(type='BUILDING_WALLS', turns=5)]
        self.assertEqual(A.queue_orders(R, S), ['build 0 WALLS'])

    def test_queue_never_picks_a_unit(self):
        S = state()
        S['cities'][0]['queue'] = []
        S['cities'][0]['canTrain'] = [dict(type='UNIT_WARRIOR', turns=2), dict(type='UNIT_SPEARMAN', turns=5), dict(type='UNIT_WORKER', turns=3)]
        self.assertEqual(A.queue_orders(R, S), [])
        self.assertIn('C0: nothing in production', A.stop_reasons(R, state(), S, None, {'goals': {}}))

    def test_promotion_prefers_combat(self):
        S = state(units=[dict(id=1, promoOptions=['PROMOTION_GUERILLA1', 'PROMOTION_COMBAT2'])])
        self.assertEqual(A.promotion_orders(S), ['command 1 PROMOTION PROMOTION_COMBAT2'])

    def test_trades_only_ok_techs_and_not_at_war(self):
        t = A.trade_orders(DIPLO)
        self.assertIn('trade 6 give tech ALPHABET get tech NATUROPATHY', t)
        self.assertNotIn('trade 6 give tech GREEK get tech NATUROPATHY', t)
        self.assertFalse([x for x in t if 'MONARCHY' in x or x.startswith('trade 17 ')], t)

    def test_refused_builds_remembered_and_skipped(self):
        G = {'goals': {}}
        A.note_refused("> build 7 BREWERY WALLS\nBREWERY cannot be built; WALLS accepted; queue now: WALLS\n> research X\nresearch set", G)
        self.assertEqual(G['refused'], {'7': ['BREWERY']})
        S = state(); S['cities'][0]['id'] = 7; S['cities'][0]['queue'] = []
        S['cities'][0]['canBuild'] = [dict(type='BUILDING_BREWERY', turns=1), dict(type='BUILDING_WALLS', turns=5)]
        self.assertEqual(A.queue_orders(R, S, G['refused']), ['build 7 WALLS'])

    def test_borders(self):
        self.assertEqual(A.border_orders('  P5 HOLY_ROMAN would sign open borders\n  P9 HITTITES would sign open borders'), ['openborders 5', 'openborders 9'])

    def test_moves_reissued_only_when_idle(self):
        G = {'goals': {'7': [3, 4]}}
        self.assertEqual(A.move_orders(state(units=[dict(id=7, x=1, y=1, canMove=True)]), G), ['move 7 3 4'])
        self.assertEqual(A.move_orders(state(units=[dict(id=7, x=1, y=1, canMove=True, mission='MISSION_MOVE_TO')]), G), [])


class AthensReplay(unittest.TestCase):
    D = '/root/play/g10/play.prev5'

    @unittest.skipUnless(os.path.exists('/root/play/g10/play.prev5/state.7.json'), 'g10 states of turns 168-169 not present')
    def test_stops_when_athens_falls(self):
        with open(f'{self.D}/state.6.json', encoding='latin-1') as f: S6 = json.load(f)
        with open(f'{self.D}/state.7.json', encoding='latin-1') as f: S7 = json.load(f)
        with open(f'{self.D}/view.7.txt', encoding='latin-1') as f: vt = f.read()
        why = A.stop_reasons(R, S6, S7, self.D, {'goals': {}}, None, vt)
        self.assertTrue(any('cities 8 -> 7' in w for w in why) and any('combat' in w for w in why), why)


    @unittest.skipUnless(os.path.exists('/root/play/g10/play.prev5/state.5.json') and os.path.exists('/root/play/g10/play'), 'g10 states not present')
    def test_defence_warns_the_turn_before(self):
        """Turn 167, the turn before Athens fell: the defence check must stop the loop for Athens. The old state's map was
        stripped (play.sh keeps it in the last three states): the current map stands in, with Athens' plot ours again."""
        import army
        cur = A.latest('/root/play/g10/play')
        with open(f'/root/play/g10/play/state.{cur}.json', encoding='latin-1') as f: M = json.load(f)['map']
        with open(f'{self.D}/state.5.json', encoding='latin-1') as f: S = json.load(f)
        S['map'] = M
        for p in S['map']['plots']:
            if (p[0], p[1]) == (63, 23): p[9] = S['game']['seat']
        d = army.Army(R, S, None).defence(A.THRESHOLD, horizon=(1,))
        why = A.stop_reasons(R, S, S, None, {'goals': {}}, d)
        self.assertTrue(any('Athens falls next turn' in w for w in why), why)


if __name__ == '__main__':
    unittest.main(argv=[sys.argv[0]], verbosity=1)
