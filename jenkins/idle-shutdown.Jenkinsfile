// Target 08: nightly idle shutdown of the TEST server.
// Create a separate Pipeline job (e.g. FiveOps-Idle-Shutdown) that reads
// this file from main. It never touches production.
//
// First runs: leave DRY_RUN ticked and check the console line
//   "... IDLE-SHUTDOWN DRY-RUN ... decision=WOULD-SHUTDOWN"
// Untick DRY_RUN only after the team approves the schedule.
pipeline {
    agent any

    triggers {
        // 20:00-20:59 Europe/London every evening; Jenkins spreads H
        cron('TZ=Europe/London\nH 20 * * *')
    }

    options {
        timestamps()
        timeout(time: 10, unit: 'MINUTES')
        disableConcurrentBuilds()
    }

    parameters {
        booleanParam(
            name: 'DRY_RUN',
            defaultValue: true,
            description: 'Only log the decision; untick to really power off idle TEST'
        )
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Idle shutdown (TEST)') {
            steps {
                withCredentials([
                    sshUserPrivateKey(
                        credentialsId: 'fiveops-test-ssh',
                        keyFileVariable: 'SSH_KEY',
                        usernameVariable: 'SSH_USER'
                    ),
                    string(
                        credentialsId: 'fiveops-test-sudo-password',
                        variable: 'SUDO_PASSWORD'
                    )
                ]) {
                    sh '''#!/usr/bin/env bash
                        set -euo pipefail
                        set +x
                        umask 077

                        SUDO_FILE=$(mktemp)
                        trap 'rm -f "$SUDO_FILE"' EXIT
                        printf '%s\\n' "$SUDO_PASSWORD" > "$SUDO_FILE"

                        export ANSIBLE_HOST_KEY_CHECKING=True

                        ansible-playbook \
                            -i /var/lib/jenkins/.config/fiveops/test.ini \
                            ansible/playbooks/idle-shutdown.yml \
                            -u "$SSH_USER" \
                            --private-key "$SSH_KEY" \
                            --become-password-file "$SUDO_FILE" \
                            -e "idle_shutdown_dry_run=${DRY_RUN}" \
                            | tee idle-shutdown.log
                    '''
                }
            }
        }
    }

    post {
        always {
            archiveArtifacts artifacts: 'idle-shutdown.log', allowEmptyArchive: true
        }
    }
}
