import re
import pandas as pd
import matplotlib.pyplot as plt

# Full log pasted by user (truncated here for processing due to message size)
log_text = """=========================
=========================
Round 1 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 2 of 300
=========================
java.io.IOException: Unexpected EOF
	at ece.cpen502.sarb.robots.RLRobot.loadLUT(RLRobot.java:77)
	at ece.cpen502.sarb.robots.RLRobot.run(RLRobot.java:115)
	at net.sf.robocode.host.proxies.HostingRobotProxy.callUserCode(HostingRobotProxy.java:290)
	at net.sf.robocode.host.proxies.HostingRobotProxy.run(HostingRobotProxy.java:229)
	at net.sf.robocode.host.proxies.BasicRobotProxy.run(BasicRobotProxy.java:42)
	at java.base/java.lang.Thread.run(Thread.java:829)
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 3 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 4 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 5 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 6 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 7 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=156 cumulative_reward=71.0 win=1 epsilon=0.9249463838986807
SYSTEM: RLRobot* skipped turn 1357
SYSTEM: RLRobot* skipped turn 1358
SYSTEM: RLRobot* skipped turn 1359
=========================
Round 8 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 9 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 10 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=144 cumulative_reward=81.0 win=1 epsilon=0.9305141408206543
SYSTEM: RLRobot* skipped turn 1382
SYSTEM: RLRobot* skipped turn 1383
=========================
Round 11 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 12 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 13 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 4
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=151 cumulative_reward=58.0 win=1 epsilon=0.9272622224580573
SYSTEM: RLRobot* skipped turn 1609
=========================
Round 14 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 15 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 16 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=112 cumulative_reward=76.0 win=1 epsilon=0.9455258940210524
SYSTEM: RLRobot* skipped turn 1276
SYSTEM: RLRobot* skipped turn 1277
SYSTEM: RLRobot* skipped turn 1278
=========================
Round 17 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 18 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=227 cumulative_reward=53.0 win=1 epsilon=0.8926788578425751
SYSTEM: RLRobot* skipped turn 2596
SYSTEM: RLRobot* skipped turn 2597
=========================
Round 19 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 20 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 21 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 22 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 23 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 24 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 25 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 26 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 27 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 28 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 29 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 30 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=145 cumulative_reward=78.0 win=1 epsilon=0.9300488837502441
SYSTEM: RLRobot* skipped turn 1500
SYSTEM: RLRobot* skipped turn 1501
=========================
Round 31 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 32 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=181 cumulative_reward=73.0 win=1 epsilon=0.9134536598864085
SYSTEM: RLRobot* skipped turn 1869
SYSTEM: RLRobot* skipped turn 1870
=========================
Round 33 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 34 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=177 cumulative_reward=53.0 win=1 epsilon=0.9152828531259647
SYSTEM: RLRobot* skipped turn 1915
SYSTEM: RLRobot* skipped turn 1916
=========================
Round 35 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 14
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=145 cumulative_reward=88.0 win=1 epsilon=0.9300488837502441
SYSTEM: RLRobot* skipped turn 1506
SYSTEM: RLRobot* skipped turn 1507
=========================
Round 36 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 37 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 38 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 39 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=187 cumulative_reward=88.0 win=1 epsilon=0.9107167220751963
SYSTEM: RLRobot* skipped turn 2044
=========================
Round 40 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=176 cumulative_reward=74.0 win=1 epsilon=0.9157407234877085
SYSTEM: RLRobot* skipped turn 1714
SYSTEM: RLRobot* skipped turn 1715
=========================
Round 41 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 42 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 43 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 44 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=154 cumulative_reward=69.0 win=1 epsilon=0.9258720244551295
SYSTEM: RLRobot* skipped turn 1636
=========================
Round 45 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 46 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 13
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=171 cumulative_reward=90.0 win=1 epsilon=0.9180335133345161
SYSTEM: RLRobot* skipped turn 1738
=========================
Round 47 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 48 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 49 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=182 cumulative_reward=69.0 win=1 epsilon=0.9129969330564653
SYSTEM: RLRobot* skipped turn 1798
SYSTEM: RLRobot* skipped turn 1799
=========================
Round 50 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 51 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=205 cumulative_reward=71.0 win=1 epsilon=0.9025550137719651
SYSTEM: RLRobot* skipped turn 2172
=========================
Round 52 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 53 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=189 cumulative_reward=77.0 win=1 epsilon=0.9098062330323018
SYSTEM: RLRobot* skipped turn 1779
=========================
Round 54 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 55 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 56 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 57 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 58 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 59 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=176 cumulative_reward=90.0 win=1 epsilon=0.9157407234877085
SYSTEM: RLRobot* skipped turn 1612
SYSTEM: RLRobot* skipped turn 1613
SYSTEM: RLRobot* skipped turn 1614
SYSTEM: RLRobot* skipped turn 1615
=========================
Round 60 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 61 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 14
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=159 cumulative_reward=93.0 win=1 epsilon=0.9235596579170025
SYSTEM: RLRobot* skipped turn 1504
SYSTEM: RLRobot* skipped turn 1505
=========================
Round 62 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=145 cumulative_reward=80.0 win=1 epsilon=0.9300488837502441
SYSTEM: RLRobot* skipped turn 1389
=========================
Round 63 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 64 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 65 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=160 cumulative_reward=67.0 win=1 epsilon=0.923097878088044
SYSTEM: RLRobot* skipped turn 1668
=========================
Round 66 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=171 cumulative_reward=66.0 win=1 epsilon=0.9180335133345161
SYSTEM: RLRobot* skipped turn 1623
=========================
Round 67 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=113 cumulative_reward=82.0 win=1 epsilon=0.9450531310740419
SYSTEM: RLRobot* skipped turn 1234
=========================
Round 68 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=130 cumulative_reward=67.0 win=1 epsilon=0.937052231077248
SYSTEM: RLRobot* skipped turn 1158
=========================
Round 69 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=166 cumulative_reward=69.19999999999999 win=1 epsilon=0.9203320437639437
SYSTEM: RLRobot* skipped turn 1723
SYSTEM: RLRobot* skipped turn 1724
=========================
Round 70 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=148 cumulative_reward=82.0 win=1 epsilon=0.9286545078450257
SYSTEM: RLRobot* skipped turn 1479
=========================
Round 71 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 72 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 73 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 74 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 13
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=198 cumulative_reward=79.0 win=1 epsilon=0.9057202836939499
SYSTEM: RLRobot* skipped turn 1882
SYSTEM: RLRobot* skipped turn 1883
=========================
Round 75 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 76 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 77 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=135 cumulative_reward=63.0 win=1 epsilon=0.9347119419591103
SYSTEM: RLRobot* skipped turn 1459
=========================
Round 78 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 79 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 15
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=139 cumulative_reward=83.0 win=1 epsilon=0.9328439196758077
SYSTEM: RLRobot* skipped turn 1404
=========================
Round 80 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 81 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=152 cumulative_reward=67.0 win=1 epsilon=0.9267985913468284
SYSTEM: RLRobot* skipped turn 1377
=========================
Round 82 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=153 cumulative_reward=74.0 win=1 epsilon=0.926335192051155
SYSTEM: RLRobot* skipped turn 1289
=========================
Round 83 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 84 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=197 cumulative_reward=65.0 win=1 epsilon=0.9061733703791394
SYSTEM: RLRobot* skipped turn 2143
=========================
Round 85 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 86 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 87 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=192 cumulative_reward=68.0 win=1 epsilon=0.9084422059237025
SYSTEM: RLRobot* skipped turn 1878
SYSTEM: RLRobot* skipped turn 1879
=========================
Round 88 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 89 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=118 cumulative_reward=83.0 win=1 epsilon=0.9426928596981636
SYSTEM: RLRobot* skipped turn 1062
=========================
Round 90 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=123 cumulative_reward=97.0 win=1 epsilon=0.9403384831029963
SYSTEM: RLRobot* skipped turn 1437
=========================
Round 91 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 92 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=195 cumulative_reward=68.0 win=1 epsilon=0.9070802238329163
SYSTEM: RLRobot* skipped turn 2321
=========================
Round 93 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=214 cumulative_reward=87.0 win=1 epsilon=0.8985016297353923
SYSTEM: RLRobot* skipped turn 2324
=========================
Round 94 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 95 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 96 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 97 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 98 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=138 cumulative_reward=88.0 win=1 epsilon=0.9333105749632893
SYSTEM: RLRobot* skipped turn 1386
=========================
Round 99 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 100 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 101 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 102 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 103 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 104 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
=========================
Round 105 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 106 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=150 cumulative_reward=69.19999999999999 win=1 epsilon=0.9277260855008077
SYSTEM: RLRobot* skipped turn 1720
=========================
Round 107 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=146 cumulative_reward=96.0 win=1 epsilon=0.9295838593083691
SYSTEM: RLRobot* skipped turn 1534
=========================
Round 108 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 109 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=165 cumulative_reward=81.0 win=1 epsilon=0.9207924399839357
SYSTEM: RLRobot* skipped turn 1444
=========================
Round 110 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 13
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=112 cumulative_reward=99.0 win=1 epsilon=0.9455258940210524
SYSTEM: RLRobot* skipped turn 984
=========================
Round 111 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 112 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=130 cumulative_reward=76.0 win=1 epsilon=0.937052231077248
SYSTEM: RLRobot* skipped turn 1316
=========================
Round 113 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=166 cumulative_reward=68.0 win=1 epsilon=0.9203320437639437
SYSTEM: RLRobot* skipped turn 1969
=========================
Round 114 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 4
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=171 cumulative_reward=43.0 win=1 epsilon=0.9180335133345161
SYSTEM: RLRobot* skipped turn 1935
=========================
Round 115 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=167 cumulative_reward=72.0 win=1 epsilon=0.9198718777420618
SYSTEM: RLRobot* skipped turn 1751
=========================
Round 116 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 117 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 118 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=167 cumulative_reward=63.8 win=1 epsilon=0.9198718777420618
SYSTEM: RLRobot* skipped turn 1775
=========================
Round 119 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 120 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=204 cumulative_reward=71.0 win=1 epsilon=0.9030065170304803
SYSTEM: RLRobot* skipped turn 2228
=========================
Round 121 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 122 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 123 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=127 cumulative_reward=72.0 win=1 epsilon=0.9384592161744048
SYSTEM: RLRobot* skipped turn 1370
SYSTEM: RLRobot* skipped turn 1371
=========================
Round 124 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 125 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 126 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 127 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 128 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=129 cumulative_reward=78.0 win=1 epsilon=0.9375209915730345
SYSTEM: RLRobot* skipped turn 1281
=========================
Round 129 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 130 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=174 cumulative_reward=60.0 win=1 epsilon=0.9166571514748953
SYSTEM: RLRobot* skipped turn 1579
=========================
Round 131 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 132 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 133 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 134 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=175 cumulative_reward=70.39999999999989 win=1 epsilon=0.916198822899158
SYSTEM: RLRobot* skipped turn 1581
=========================
Round 135 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=95 cumulative_reward=75.0 win=1 epsilon=0.95359914529942
SYSTEM: RLRobot* skipped turn 961
=========================
Round 136 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 137 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=159 cumulative_reward=86.0 win=1 epsilon=0.9235596579170025
SYSTEM: RLRobot* skipped turn 1532
=========================
Round 138 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 139 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 140 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 141 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=213 cumulative_reward=80.0 win=1 epsilon=0.8989511052880362
SYSTEM: RLRobot* skipped turn 2045
=========================
Round 142 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 143 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 14
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=136 cumulative_reward=96.60000000000001 win=1 epsilon=0.9342445859881309
SYSTEM: RLRobot* skipped turn 1331
=========================
Round 144 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 145 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=176 cumulative_reward=58.0 win=1 epsilon=0.9157407234877085
SYSTEM: RLRobot* skipped turn 1767
=========================
Round 146 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 147 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 148 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 149 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 150 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 151 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=144 cumulative_reward=83.0 win=1 epsilon=0.9305141408206543
SYSTEM: RLRobot* skipped turn 1450
=========================
Round 152 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=170 cumulative_reward=76.0 win=1 epsilon=0.9184927597143733
SYSTEM: RLRobot* skipped turn 1598
=========================
Round 153 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 154 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=165 cumulative_reward=83.0 win=1 epsilon=0.9207924399839357
SYSTEM: RLRobot* skipped turn 1881
=========================
Round 155 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 156 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 157 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=219 cumulative_reward=80.0 win=1 epsilon=0.8962576207922821
SYSTEM: RLRobot* skipped turn 2381
=========================
Round 158 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=83 cumulative_reward=76.0 win=1 epsilon=0.9593393788247946
SYSTEM: RLRobot* skipped turn 991
=========================
Round 159 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 160 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 161 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=204 cumulative_reward=52.0 win=1 epsilon=0.9030065170304803
SYSTEM: RLRobot* skipped turn 2160
=========================
Round 162 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 163 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 164 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 165 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=166 cumulative_reward=60.0 win=1 epsilon=0.9203320437639437
SYSTEM: RLRobot* skipped turn 1873
=========================
Round 166 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=95 cumulative_reward=76.4 win=1 epsilon=0.95359914529942
SYSTEM: RLRobot* skipped turn 993
=========================
Round 167 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=144 cumulative_reward=53.0 win=1 epsilon=0.9305141408206543
SYSTEM: RLRobot* skipped turn 1618
=========================
Round 168 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 169 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=165 cumulative_reward=61.0 win=1 epsilon=0.9207924399839357
SYSTEM: RLRobot* skipped turn 1644
=========================
Round 170 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 171 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=181 cumulative_reward=66.0 win=1 epsilon=0.9134536598864085
SYSTEM: RLRobot* skipped turn 1884
=========================
Round 172 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 173 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 174 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 175 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=192 cumulative_reward=80.0 win=1 epsilon=0.9084422059237025
SYSTEM: RLRobot* skipped turn 2179
SYSTEM: RLRobot* skipped turn 2180
=========================
Round 176 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 177 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=155 cumulative_reward=79.0 win=1 epsilon=0.925409088442902
SYSTEM: RLRobot* skipped turn 1491
SYSTEM: RLRobot* skipped turn 1492
=========================
Round 178 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 179 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 180 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 181 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 182 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 4
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=148 cumulative_reward=51.0 win=1 epsilon=0.9286545078450257
SYSTEM: RLRobot* skipped turn 1681
=========================
Round 183 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 184 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 185 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 186 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 187 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=160 cumulative_reward=65.0 win=1 epsilon=0.923097878088044
SYSTEM: RLRobot* skipped turn 1694
=========================
Round 188 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=190 cumulative_reward=69.0 win=1 epsilon=0.9093513299157857
SYSTEM: RLRobot* skipped turn 1785
=========================
Round 189 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 190 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 191 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 192 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 193 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 194 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 195 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=183 cumulative_reward=55.0 win=1 epsilon=0.9125404345899372
SYSTEM: RLRobot* skipped turn 2068
=========================
Round 196 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=194 cumulative_reward=77.0 win=1 epsilon=0.9075339908283304
SYSTEM: RLRobot* skipped turn 1923
SYSTEM: RLRobot* skipped turn 1924
=========================
Round 197 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 16
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=169 cumulative_reward=98.0 win=1 epsilon=0.9189522358322894
SYSTEM: RLRobot* skipped turn 1807
=========================
Round 198 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 199 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=239 cumulative_reward=65.0 win=1 epsilon=0.8873374893756012
SYSTEM: RLRobot* skipped turn 2331
=========================
Round 200 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 201 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=144 cumulative_reward=84.0 win=1 epsilon=0.9305141408206543
SYSTEM: RLRobot* skipped turn 1375
SYSTEM: RLRobot* skipped turn 1376
=========================
Round 202 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 203 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 2
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=129 cumulative_reward=46.0 win=1 epsilon=0.9375209915730345
SYSTEM: RLRobot* skipped turn 1303
=========================
Round 204 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 205 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 206 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 207 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 208 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=112 cumulative_reward=87.0 win=1 epsilon=0.9455258940210524
SYSTEM: RLRobot* skipped turn 1175
=========================
Round 209 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=148 cumulative_reward=69.0 win=1 epsilon=0.9286545078450257
SYSTEM: RLRobot* skipped turn 1522
=========================
Round 210 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=178 cumulative_reward=69.0 win=1 epsilon=0.9148252116994018
SYSTEM: RLRobot* skipped turn 1671
=========================
Round 211 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=186 cumulative_reward=62.0 win=1 epsilon=0.9111723082293108
SYSTEM: RLRobot* skipped turn 2066
=========================
Round 212 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=157 cumulative_reward=76.0 win=1 epsilon=0.9244839107067314
SYSTEM: RLRobot* skipped turn 1639
=========================
Round 213 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 214 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 16
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=91 cumulative_reward=108.0 win=1 epsilon=0.9555087299739674
SYSTEM: RLRobot* skipped turn 1013
SYSTEM: RLRobot* skipped turn 1014
SYSTEM: RLRobot* skipped turn 1015
=========================
Round 215 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 216 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 217 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 218 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 219 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 4
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=95 cumulative_reward=50.0 win=1 epsilon=0.95359914529942
SYSTEM: RLRobot* skipped turn 1040
SYSTEM: RLRobot* skipped turn 1041
=========================
Round 220 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 221 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 222 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=147 cumulative_reward=92.0 win=1 epsilon=0.929119067378715
SYSTEM: RLRobot* skipped turn 1558
=========================
Round 223 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=159 cumulative_reward=70.0 win=1 epsilon=0.9235596579170025
SYSTEM: RLRobot* skipped turn 1767
=========================
Round 224 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 225 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 226 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 13
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=178 cumulative_reward=91.59999999999998 win=1 epsilon=0.9148252116994018
SYSTEM: RLRobot* skipped turn 1718
SYSTEM: RLRobot* skipped turn 1719
=========================
Round 227 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 228 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 229 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 230 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 231 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=179 cumulative_reward=58.09999999999998 win=1 epsilon=0.9143677990935521
SYSTEM: RLRobot* skipped turn 1664
SYSTEM: RLRobot* skipped turn 1665
=========================
Round 232 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=176 cumulative_reward=61.0 win=1 epsilon=0.9157407234877085
SYSTEM: RLRobot* skipped turn 1747
SYSTEM: RLRobot* skipped turn 1748
=========================
Round 233 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
SYSTEM: RLRobot* skipped turn 1780
Episode 1 finished: steps=185 cumulative_reward=74.0 win=1 epsilon=0.911628122290456
=========================
Round 234 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 235 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=187 cumulative_reward=66.0 win=1 epsilon=0.9107167220751963
SYSTEM: RLRobot* skipped turn 2088
=========================
Round 236 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 237 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=115 cumulative_reward=71.0 win=1 epsilon=0.9441083142062507
SYSTEM: RLRobot* skipped turn 1325
=========================
Round 238 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=157 cumulative_reward=60.0 win=1 epsilon=0.9244839107067314
SYSTEM: RLRobot* skipped turn 1666
=========================
Round 239 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 240 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=135 cumulative_reward=71.0 win=1 epsilon=0.9347119419591103
SYSTEM: RLRobot* skipped turn 1231
SYSTEM: RLRobot* skipped turn 1232
=========================
Round 241 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 242 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 243 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 244 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 245 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=129 cumulative_reward=69.0 win=1 epsilon=0.9375209915730345
SYSTEM: RLRobot* skipped turn 1299
=========================
Round 246 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=176 cumulative_reward=59.0 win=1 epsilon=0.9157407234877085
SYSTEM: RLRobot* skipped turn 2012
=========================
Round 247 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 248 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 249 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 250 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=187 cumulative_reward=58.89999999999996 win=1 epsilon=0.9107167220751963
SYSTEM: RLRobot* skipped turn 1962
=========================
Round 251 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 252 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 253 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=180 cumulative_reward=61.0 win=1 epsilon=0.9139106151940054
SYSTEM: RLRobot* skipped turn 1882
=========================
Round 254 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=171 cumulative_reward=60.0 win=1 epsilon=0.9180335133345161
SYSTEM: RLRobot* skipped turn 1905
=========================
Round 255 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 256 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=241 cumulative_reward=83.0 win=1 epsilon=0.8864503737205981
SYSTEM: RLRobot* skipped turn 2183
=========================
Round 257 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 258 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 9
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=189 cumulative_reward=72.0 win=1 epsilon=0.9098062330323018
SYSTEM: RLRobot* skipped turn 1990
=========================
Round 259 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=158 cumulative_reward=50.0 win=1 epsilon=0.9240216687513781
SYSTEM: RLRobot* skipped turn 1594
=========================
Round 260 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=166 cumulative_reward=65.0 win=1 epsilon=0.9203320437639437
SYSTEM: RLRobot* skipped turn 1749
=========================
Round 261 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=193 cumulative_reward=62.2 win=1 epsilon=0.9079879848207407
SYSTEM: RLRobot* skipped turn 2031
=========================
Round 262 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=161 cumulative_reward=71.0 win=1 epsilon=0.9226363291490001
SYSTEM: RLRobot* skipped turn 1363
=========================
Round 263 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=183 cumulative_reward=67.0 win=1 epsilon=0.9125404345899372
SYSTEM: RLRobot* skipped turn 1789
=========================
Round 264 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 5
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=178 cumulative_reward=55.0 win=1 epsilon=0.9148252116994018
SYSTEM: RLRobot* skipped turn 1794
=========================
Round 265 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 266 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 13
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=137 cumulative_reward=87.0 win=1 epsilon=0.9337774636951368
SYSTEM: RLRobot* skipped turn 1460
=========================
Round 267 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 268 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 269 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 270 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 271 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 272 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 273 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=168 cumulative_reward=55.0 win=1 epsilon=0.9194119418031909
SYSTEM: RLRobot* skipped turn 1809
=========================
Round 274 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 6
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=166 cumulative_reward=61.0 win=1 epsilon=0.9203320437639437
SYSTEM: RLRobot* skipped turn 1733
=========================
Round 275 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=157 cumulative_reward=57.0 win=1 epsilon=0.9244839107067314
SYSTEM: RLRobot* skipped turn 1503
=========================
Round 276 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 277 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 11
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=164 cumulative_reward=70.0 win=1 epsilon=0.9212530665171942
SYSTEM: RLRobot* skipped turn 1765
=========================
Round 278 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 279 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=153 cumulative_reward=83.0 win=1 epsilon=0.926335192051155
SYSTEM: RLRobot* skipped turn 1441
=========================
Round 280 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 281 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 282 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 283 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=155 cumulative_reward=82.0 win=1 epsilon=0.925409088442902
SYSTEM: RLRobot* skipped turn 1597
=========================
Round 284 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 285 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 286 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 287 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=123 cumulative_reward=82.0 win=1 epsilon=0.9403384831029963
SYSTEM: RLRobot* skipped turn 1435
SYSTEM: RLRobot* skipped turn 1436
=========================
Round 288 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=173 cumulative_reward=76.0 win=1 epsilon=0.9171157093295601
SYSTEM: RLRobot* skipped turn 1612
SYSTEM: RLRobot* skipped turn 1613
=========================
Round 289 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 290 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 7
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=153 cumulative_reward=54.0 win=1 epsilon=0.926335192051155
SYSTEM: RLRobot* skipped turn 1666
=========================
Round 291 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 292 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 10
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=149 cumulative_reward=68.0 win=1 epsilon=0.9281901805911033
SYSTEM: RLRobot* skipped turn 1362
=========================
Round 293 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 8
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=184 cumulative_reward=68.0 win=1 epsilon=0.9120841643726423
SYSTEM: RLRobot* skipped turn 1728
=========================
Round 294 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=156 cumulative_reward=82.0 win=1 epsilon=0.9249463838986807
SYSTEM: RLRobot* skipped turn 1556
=========================
Round 295 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 296 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 297 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 12
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=145 cumulative_reward=86.0 win=1 epsilon=0.9300488837502441
SYSTEM: RLRobot* skipped turn 1488
=========================
Round 298 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
=========================
Round 299 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================
SYSTEM: Bonus for killing sample.Crazy: 2
SYSTEM: ece.cpen502.sarb.robots.RLRobot* wins the round.
Episode 1 finished: steps=139 cumulative_reward=44.0 win=1 epsilon=0.9328439196758077
SYSTEM: RLRobot* skipped turn 1641
=========================
Round 300 of 300
=========================
==============================================
EXPERIMENT: 3a_decay
Alpha: 0.1, Gamma: 0.95, OnPolicy: false
==============================================

"""

# For safety, extract only episode lines & round headers
round_re = re.compile(r"Round\s+(\d+)\s+of\s+300")
ep_re = re.compile(r"Episode 1 finished: steps=(\d+)\s+cumulative_reward=([-0-9.]+)\s+win=(\d+)\s+epsilon=([0-9.]+)")

round_positions = [(m.start(), int(m.group(1))) for m in round_re.finditer(log_text)]
episodes = []

def get_round(pos):
    r = None
    for rp, rn in round_positions:
        if rp <= pos:
            r = rn
        else:
            break
    return r

for m in ep_re.finditer(log_text):
    steps = int(m.group(1))
    reward = float(m.group(2))
    win = int(m.group(3))
    eps = float(m.group(4))
    rnd = get_round(m.start())
    if rnd:
        episodes.append((rnd, steps, reward, win, eps))

df = pd.DataFrame(episodes, columns=["round", "steps", "cumulative_reward", "win", "epsilon"])
df = df.sort_values("round")

df_path = "/Users/Omar/robocode/robots/ece/cpen502/sarb/robots/mnt/data/run_3a_decay.csv"
df.to_csv(df_path, index=False)

# Rolling average for smoothing
df["reward_ma10"] = df["cumulative_reward"].rolling(10, min_periods=1).mean()

plt.figure(figsize=(8,5))
plt.plot(df["round"], df["cumulative_reward"], alpha=0.3, label="Episode reward")
plt.plot(df["round"], df["reward_ma10"], label="10-episode moving avg")
plt.xlabel("Round")
plt.ylabel("Cumulative Reward")
plt.title("Learning Curve – Experiment 3a_decay (ε decay 0.9995→0.05)")
plt.grid(True)
plt.legend()

png_path = "/Users/Omar/robocode/robots/ece/cpen502/sarb/robots/mnt/data/run_3a_decay.png"
plt.savefig(png_path, dpi=150, bbox_inches="tight")
png_path
