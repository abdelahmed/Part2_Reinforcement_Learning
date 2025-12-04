package ece.cpen502.sarb.robots;

import robocode.AdvancedRobot;
import robocode.ScannedRobotEvent;
import robocode.BulletHitEvent;
import robocode.HitByBulletEvent;
import robocode.WinEvent;
import robocode.DeathEvent;

import sarb.LUTImplementation;
import sarb.QLearningAgent;
import java.io.File;
import java.io.PrintStream;
import java.io.IOException;
import java.io.BufferedReader;
import java.io.FileInputStream;
import java.io.InputStreamReader;
import robocode.RobocodeFileOutputStream;


/**
 * Skeleton RL robot that delegates action selection and learning
 * to a LUT-based Q-learning agent. This skeleton implements the
 * quantisation described in `Part_2/STATE.md` and shows where to
 * call the agent methods.
 */
public class RLRobot extends AdvancedRobot {
    private QLearningAgent agent;
    private LUTImplementation lut;
    private final int[] bins = new int[] {4, 8, 3, 3, 2}; // distance, bearing, ourEnergy, enemyEnergy, relVel (reduced for 200KB limit)
    private final int numActions = 6;

    // runtime state holders
    private double[] lastState; // discrete indices as doubles
    private double[] currentState; // track current state for proper transitions
    private int lastAction = -1;
    private int episodeCount = 0;
    private int stepCount = 0;
    private double cumulativeReward = 0.0;
    private java.io.PrintWriter logWriter = null;
    private int checkpointFreq = 50; // episodes
    private boolean useIntermediateRewards = true;
    
    // ============================================
    // EXPERIMENT CONFIGURATION - Change these for different runs
    // ============================================
    private String experimentName = "3a_decay";  // Change: 2b_qlearning, 2b_sarsa, 2c_alpha05, 2c_gamma08, etc.
    private String lutFileName = "RLRobot_3a_decay.txt";  // Match experiment name
    private double alphaValue = 0.1;      // 2c: Try 0.05, 0.1, 0.2, 0.3, 0.5
    private double gammaValue = 0.95;     // 2c: Try 0.8, 0.9, 0.95, 0.99
    private boolean onPolicyValue = false; // 2b: false=Q-learning, true=SARSA
    // ============================================
    
    private double epsilonDecay = 0.9995;
    private double minEpsilon = 0.05;

    /**
     * Load LUT using Robocode-compliant file I/O
     * Reading is allowed from data files, only writing requires RobocodeFileOutputStream
     */
    private void loadLUT() throws IOException {
        File lutFile = getDataFile(lutFileName);
        try (BufferedReader br = new BufferedReader(new InputStreamReader(new FileInputStream(lutFile)))) {
            String[] header = br.readLine().trim().split("\\s+");
            int dims = Integer.parseInt(header[0]);
            int nA = Integer.parseInt(header[1]);
            String[] binLine = br.readLine().trim().split("\\s+");
            
            if (dims != bins.length || nA != numActions) {
                throw new IOException("LUT structure mismatch: expected " + bins.length + " dims, " + numActions + " actions");
            }
            
            // Read all Q-values (4×8×3×3×2 = 576 states)
            for (int s = 0; s < (4*8*3*3*2); s++) {
                for (int a = 0; a < numActions; a++) {
                    String line = br.readLine();
                    if (line == null) throw new IOException("Unexpected EOF");
                    lut.setQ(s, a, Double.parseDouble(line.trim()));
                }
            }
        }
    }

    /**
     * Save LUT using Robocode-compliant file I/O
     */
    private void saveLUT() throws IOException {
        File lutFile = getDataFile(lutFileName);
        try (PrintStream ps = new PrintStream(new RobocodeFileOutputStream(lutFile))) {
            // Write header: dimensions and actions
            ps.println(bins.length + " " + numActions);
            // Write bins
            for (int b : bins) ps.print(b + " ");
            ps.println();
            // Write all Q-values (4×8×3×3×2 = 576 states)
            for (int s = 0; s < (4*8*3*3*2); s++) {
                for (int a = 0; a < numActions; a++) {
                    ps.println(lut.getQ(s, a));
                }
            }
        }
    }

    @Override
    public void run() {
        // initialise agent and LUT
        lut = new LUTImplementation(bins, numActions);
        
        // Try to load existing LUT for persistent learning
        File lutFile = getDataFile(lutFileName);
        
        boolean lutLoaded = false;
        if (lutFile.exists() && lutFile.length() > 0) {
            try {
                loadLUT();
                lutLoaded = true;
            } catch (Exception e) {
                e.printStackTrace(out);
                lutFile.delete();
            }
        } else if (lutFile.exists()) {
            lutFile.delete();
        } else {
        }
        
        if (!lutLoaded) {
            lut.initialiseLUT();
        }

        // Use experiment configuration parameters
        double alpha = alphaValue;
        double gamma = gammaValue;
        double epsilon = 1.0; // start with full exploration
        boolean onPolicy = onPolicyValue;

        out.println("==============================================");
        out.println("EXPERIMENT: " + experimentName);
        out.println("Alpha: " + alpha + ", Gamma: " + gamma + ", OnPolicy: " + onPolicy);
        out.println("==============================================");

        agent = new QLearningAgent(lut, alpha, gamma, epsilon, onPolicy);

        // No logging to files; runtime prints will be used instead

        setAdjustGunForRobotTurn(true);
        setAdjustRadarForGunTurn(true);

        // main loop: scan for enemy
        while (true) {
            // Narrow radar sweep to maintain lock
            setTurnRadarRight(45);
            execute();
        }
    }

    @Override
    public void onScannedRobot(ScannedRobotEvent e) {
        // Compute discrete state (reduced for 200KB limit: 4×8×3×3×2 = 576 states × 6 actions = 3,456 values)
        double distance = e.getDistance();
        int distIdx;
        if (distance <= 200) distIdx = 0;
        else if (distance <= 400) distIdx = 1;
        else if (distance <= 600) distIdx = 2;
        else distIdx = 3;

        double bearing = e.getBearing(); // relative bearing (-180,180]
        double bearing360 = (bearing + 360) % 360; // 0..360
        int bearingIdx = Math.min(7, (int) (bearing360 / 45.0)); // 8 directions

        double ourE = getEnergy();
        int ourEIdx = (ourE <= 30) ? 0 : (ourE <= 70) ? 1 : 2;

        double enemyE = e.getEnergy();
        int enemyEIdx = (enemyE <= 30) ? 0 : (enemyE <= 70) ? 1 : 2;

        double relVel = e.getVelocity() - getVelocity();
        int velIdx = (relVel < 0) ? 0 : 1;

        double[] discreteState = new double[] { distIdx, bearingIdx, ourEIdx, enemyEIdx, velIdx };

        // choose action for current state (needed for SARSA as nextAction)
        int currentAction = agent.chooseAction(discreteState);

        // update previous transition (if any)
        if (lastState != null && lastAction != -1) {
            double reward = 0.0;
            if (useIntermediateRewards) {
                // Provide shaped rewards based on distance and energy
                if (distance < 200 && ourE > enemyE) {
                    reward = 0.05; // reward being close with energy advantage
                } else if (distance > 500) {
                    reward = -0.05; // penalize being too far
                } else {
                    reward = -0.01; // small step penalty
                }
            }
            // if agent is on-policy, pass nextAction for SARSA; otherwise use Q-learning update
            agent.updateQ(lastState, lastAction, reward, discreteState, currentAction);
        }

        // Aim gun at enemy
        double absoluteBearing = getHeading() + bearing;
        double gunTurn = absoluteBearing - getGunHeading();
        // Normalize to [-180, 180]
        while (gunTurn > 180) gunTurn -= 360;
        while (gunTurn < -180) gunTurn += 360;
        setTurnGunRight(gunTurn);
        
        // execute mapped action (reduced to 6 for memory efficiency)
        switch (currentAction) {
            case 0: ahead(50); break;
            case 1: back(50); break;
            case 2: turnLeft(30); break;
            case 3: turnRight(30); break;
            case 4: if (getGunHeat() == 0) fire(1.0); break;
            case 5: if (getGunHeat() == 0) fire(2.0); break;
            default: break;
        }

        stepCount++;
        currentState = discreteState;
        lastState = discreteState;
        lastAction = currentAction;
        
        // Apply epsilon decay
        if (agent.getEpsilon() > minEpsilon) {
            agent.setEpsilon(agent.getEpsilon() * epsilonDecay);
        }
        // cumulativeReward is updated in event handlers when rewards occur
    }

    @Override
    public void onBulletHit(BulletHitEvent event) {
        // positive reward for hitting enemy
        double r = 5.0 * event.getBullet().getPower();
        cumulativeReward += r;
        if (lastState != null && lastAction != -1 && currentState != null) {
            agent.updateQ(lastState, lastAction, r, currentState);
        }
    }

    @Override
    public void onHitByBullet(HitByBulletEvent event) {
        double r = -2.0 * event.getPower();
        cumulativeReward += r;
        if (lastState != null && lastAction != -1 && currentState != null) {
            agent.updateQ(lastState, lastAction, r, currentState);
        }
    }

    @Override
    public void onWin(WinEvent event) {
        // big positive terminal reward
        double r = 50.0;
        cumulativeReward += r;
        if (lastState != null && lastAction != -1) agent.updateQ(lastState, lastAction, r, lastState);
        episodeCount++;
        // log episode
        if (logWriter != null) logWriter.println(episodeCount + "," + stepCount + "," + cumulativeReward + ",1," + agent.getEpsilon());
        out.println("Episode " + episodeCount + " finished: steps=" + stepCount + " cumulative_reward=" + cumulativeReward + " win=1 epsilon=" + agent.getEpsilon());
        
        // Save LUT after every round for persistent learning across rounds
        try {
            saveLUT();
            File lutFile = getDataFile(lutFileName);
        } catch (Exception e) {
            e.printStackTrace(out);
        }
        
        // reset episode stats
        stepCount = 0; cumulativeReward = 0.0; lastState = null; lastAction = -1; currentState = null;
    }

    @Override
    public void onDeath(DeathEvent event) {
        double r = -50.0;
        cumulativeReward += r;
        if (lastState != null && lastAction != -1) agent.updateQ(lastState, lastAction, r, lastState);
        episodeCount++;
        out.println("Episode " + episodeCount + " finished: steps=" + stepCount + " cumulative_reward=" + cumulativeReward + " win=0 epsilon=" + agent.getEpsilon());
        
        // Save LUT after every round for persistent learning across rounds
        try {
            saveLUT();
            File lutFile = getDataFile(lutFileName);
            out.println("DEBUG: Saved LUT to " + lutFile.getAbsolutePath() + " (size: " + lutFile.length() + " bytes)");
        } catch (Exception e) {
            out.println("ERROR: Failed to save LUT: " + e.getMessage());
            e.printStackTrace(out);
        }
        
        stepCount = 0; cumulativeReward = 0.0; lastState = null; lastAction = -1; currentState = null;
    }
}
