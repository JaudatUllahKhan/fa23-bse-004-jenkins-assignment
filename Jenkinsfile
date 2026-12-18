pipeline {
    agent {
        label 'fa23-bse-004-linux'
    }

    options {
        skipDefaultCheckout(true)
        disableConcurrentBuilds()
    }

    triggers {
        pollSCM('H/2 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                deleteDir()
                script {
                    def revision = checkout scm
                    env.GIT_COMMIT = revision.GIT_COMMIT
                    env.GIT_BRANCH = revision.GIT_BRANCH
                }
            }
        }

        stage('Environment Check') {
            steps {
                sh 'echo Job Name: $JOB_NAME'
                sh 'echo Build Number: $BUILD_NUMBER'
                sh 'echo Agent Name: $NODE_NAME'
                sh 'python3 --version'
            }
        }

        stage('Install Dependencies') {
            steps {
                catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                    sh 'python3 -m venv .venv'
                    sh '.venv/bin/python -m pip install -r requirements.txt'
                }
            }
        }

        stage('Test') {
            steps {
                script {
                    env.TEST_EXIT_CODE = sh(
                        script: '.venv/bin/python -m pytest test_app.py -v --junitxml=pytest-results.xml',
                        returnStatus: true
                    ).toString()

                    if (env.TEST_EXIT_CODE != '0') {
                        catchError(buildResult: 'FAILURE', stageResult: 'FAILURE') {
                            error('Automated tests failed')
                        }
                    }
                }
            }
        }

        stage('Generate Report') {
            steps {
                sh 'python3 generate_report.py'
            }
        }

        stage('Archive Artifacts') {
            steps {
                archiveArtifacts artifacts: 'pytest-results.xml,test-report.json',
                                 fingerprint: true
            }
        }

        stage('Send Report') {
            steps {
                sh '''
                    curl --fail --silent --show-error --max-time 20 \
                    -X POST \
                    -H "Content-Type: application/json" \
                    --data-binary @test-report.json \
                    http://host.docker.internal:5001/report
                '''
            }
        }
    }
}
