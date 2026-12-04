pipeline {
    agent none

    options {
        timestamps()
        disableConcurrentBuilds()
        skipDefaultCheckout(true)
        timeout(time: 60, unit: 'MINUTES')
    }

    parameters {
        booleanParam(
            name: 'ENABLE_PRODUCTION_DEPLOY',
            defaultValue: false,
            description: 'Enable only after production acceptance'
        )
    }

    stages {
        stage('Production Safety Gate') {
            steps {
                script {
                    if (params.ENABLE_PRODUCTION_DEPLOY) {
                        error('Production locked pending trusted infrastructure acceptance')
                    }
                    echo 'Production remains safely disabled'
                }
            }
        }

        stage('Trusted Production Workflow') {
            when {
                beforeAgent true
                expression {
                    params.ENABLE_PRODUCTION_DEPLOY
                }
            }

            agent {
                label 'fiveops-trusted-prod'
            }

            stages {
                stage('Validate Approved Release') {
                    steps {
                        deleteDir()
                        checkout scm

                        script {
                            def release = sh(
                                returnStdout: true,
                                script: '''#!/usr/bin/env bash
set -euo pipefail

python3 - <<'PY'
import json
import os
import re
import subprocess

path = "/etc/fiveops-production/approved-release.json"

info = os.stat(path)
if info.st_uid != 0 or info.st_mode & 0o022:
    raise SystemExit("Insecure release metadata permissions")

with open(path) as f:
    release = json.load(f)

commit = release["source_commit"]
digest = release["image_digest"]

if not re.fullmatch(r"[a-f0-9]{40}", commit):
    raise SystemExit("Invalid source commit")

if not re.fullmatch(
    r"ghcr[.]io/fiveops-bcu/support-app@sha256:[a-f0-9]{64}",
    digest
):
    raise SystemExit("Invalid image digest")

if not release["evidence_reference"].strip():
    raise SystemExit("Missing release evidence")

subprocess.run(
    ["git", "merge-base", "--is-ancestor", commit, "HEAD"],
    check=True
)

print(commit, digest)
PY
'''
                            ).trim().tokenize()

                            env.RELEASE_COMMIT = release[0]
                            env.RELEASE_VERSION = release[0].take(7)
                            env.RELEASE_DIGEST = release[1]

                            echo "Release: ${env.RELEASE_COMMIT}"
                            echo "Digest: ${env.RELEASE_DIGEST}"
                        }
                    }
                }

                stage('Authorised Production Approval') {
                    steps {
                        timeout(time: 15, unit: 'MINUTES') {
                            script {
                                def approver = input(
                                    message: "Approve production release ${env.RELEASE_VERSION}, digest ${env.RELEASE_DIGEST}?",
                                    ok: 'Approve Production',
                                    submitter: 'yasin,aissatou',
                                    submitterParameter: 'PRODUCTION_APPROVER'
                                )

                                if (!(approver.toString() in ['yasin', 'aissatou'])) {
                                    error('Unauthorised production approver')
                                }

                                echo "Production approved by ${approver}"
                            }
                        }
                    }
                }

                stage('Deploy to Production') {
                    steps {
                        sshagent(credentials: ['fiveops-prod-ssh']) {
                            withCredentials([
                                string(
                                    credentialsId: 'fiveops-prod-vault-password',
                                    variable: 'VAULT_PASSWORD'
                                ),
                                string(
                                    credentialsId: 'fiveops-prod-sudo-password',
                                    variable: 'SUDO_PASSWORD'
                                )
                            ]) {
                                sh '''#!/usr/bin/env bash
set -euo pipefail
set +x
umask 077

SECRET_DIR=$(mktemp -d)
trap 'rm -rf "$SECRET_DIR"' EXIT

printf '%s\\n' "$VAULT_PASSWORD" > "$SECRET_DIR/vault"
printf '%s\\n' "$SUDO_PASSWORD" > "$SECRET_DIR/sudo"

export ANSIBLE_HOST_KEY_CHECKING=True

ansible-playbook \
    -i /etc/fiveops-production/prod.ini \
    ansible/playbooks/deploy-prod.yml \
    -u deploy \
    --ssh-common-args="-o StrictHostKeyChecking=yes -o UserKnownHostsFile=/etc/fiveops-production/known_hosts -o BatchMode=yes" \
    --vault-password-file "$SECRET_DIR/vault" \
    --become-password-file "$SECRET_DIR/sudo" \
    -e @/etc/fiveops-production/prod-secrets.yml \
    -e "app_image=ghcr.io/fiveops-bcu/support-app:${RELEASE_VERSION}" \
    -e "app_version=${RELEASE_VERSION}" \
    -e "app_digest=${RELEASE_DIGEST}"
'''
                            }
                        }
                    }
                }
            }
        }
    }
}
