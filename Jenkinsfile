pipeline {
    agent { label 'midterm-ec2' }
    options { disableConcurrentBuilds(); skipDefaultCheckout(true); timestamps() }
    triggers { githubPush() }

    environment {
        TESTS_REPO = 'https://github.com/StepUpSol/csc418-a3-tests.git'
    }

    stages {
        stage('Fetch app') {
            steps {
                deleteDir()
                checkout scm
                script {
                    // Pull the email address of the committer who triggered this build
                    // (per assignment: 'DO NOT HARD CODE MY EMAIL ADDRESS')
                    env.AUTHOR_EMAIL = sh(
                        script: "git log -1 --format='%ae'",
                        returnStdout: true
                    ).trim()
                    env.AUTHOR_NAME = sh(
                        script: "git log -1 --format='%an'",
                        returnStdout: true
                    ).trim()
                    env.GIT_COMMIT = sh(
                        script: 'git rev-parse HEAD',
                        returnStdout: true
                    ).trim()
                    echo "Triggered by commit ${env.GIT_COMMIT} from ${env.AUTHOR_NAME} <${env.AUTHOR_EMAIL}>"
                }
            }
        }

        stage('Build & Deploy') {
            steps {
                sh '''
                    set -eu
                    docker compose down -v --remove-orphans || true
                    docker compose up -d --build
                    echo "Waiting for app to be reachable..."
                    for i in $(seq 1 30); do
                      code=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:8088/ || echo 000)
                      if [ "$code" = "200" ]; then echo "App is up (HTTP 200)"; break; fi
                      sleep 2
                    done
                '''
            }
        }

        stage('Run Selenium tests (containerized)') {
            steps {
                sh '''
                    set -eu
                    rm -rf tests-repo
                    git clone "$TESTS_REPO" tests-repo
                    docker build -t csc418-a3-tests:latest tests-repo
                    mkdir -p test-reports
                    docker run --rm \
                      --network host \
                      -e APP_URL=http://localhost:8088 \
                      -v "$(pwd)/test-reports":/app/reports \
                      csc418-a3-tests:latest \
                      > test-reports/output.log 2>&1 \
                      && echo "TESTS_STATUS=PASS" > test-reports/status.env \
                      || echo "TESTS_STATUS=FAIL" > test-reports/status.env
                    cat test-reports/output.log | tail -n 80
                    cat test-reports/status.env
                '''
                archiveArtifacts artifacts: 'test-reports/*', allowEmptyArchive: true
            }
        }
    }

    post {
        always {
            script {
                def testStatus = sh(script: "grep -o 'PASS\\|FAIL' test-reports/status.env 2>/dev/null || echo UNKNOWN",
                                    returnStdout: true).trim()
                def log = sh(script: "tail -n 60 test-reports/output.log 2>/dev/null || echo 'no log'",
                             returnStdout: true)
                withEnv([
                    "BUILD_RESULT=${currentBuild.currentResult}",
                    "TEST_RESULT=${testStatus}",
                    "TEST_LOG=${log}",
                ]) {
                    withCredentials([string(credentialsId: 'midterm-gmail-app-password',
                                            variable: 'GMAIL_APP_PASSWORD')]) {
                        sh 'python3 notify.py'
                    }
                }
            }
        }
    }
}
