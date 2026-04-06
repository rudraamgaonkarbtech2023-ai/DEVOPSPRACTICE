// ============================================================
//  Jenkinsfile  —  Sub Task 5: Jenkins Pipeline
//  Student Feedback Registration Form — DevOps CA2
// ============================================================
//
//  How to use:
//  1. Install Jenkins (https://www.jenkins.io/download/)
//  2. Create a new Pipeline job in Jenkins
//  3. In "Pipeline" section, set:
//       Definition   → "Pipeline script from SCM"  (if using Git)
//          OR
//       Definition   → "Pipeline script"  (paste this file directly)
//  4. Click "Build Now"
//
//  Stages:
//   1. Checkout   – pull source code from SCM / local workspace
//   2. Setup      – install Python dependencies (selenium, webdriver-manager)
//   3. Lint       – optional static analysis (pyflakes)
//   4. Test       – run Selenium test suite, capture XML report
//   5. Report     – publish JUnit test results in Jenkins UI
//   6. Archive    – save test report as build artifact
// ============================================================

pipeline {

    agent any   // run on any available Jenkins agent

    // ── Environment variables ──────────────────────────────
    environment {
        PYTHON        = 'python'             // change to 'python3' on Linux/macOS
        PROJECT_DIR   = '.'                  // project root relative to workspace
        REPORT_FILE   = 'test-results.xml'
        VENV_DIR      = 'venv'
    }

    // ── Pipeline options ───────────────────────────────────
    options {
        timestamps()                         // add timestamps to console log
        timeout(time: 15, unit: 'MINUTES')   // fail if build takes > 15 min
        buildDiscarder(logRotator(numToKeepStr: '10'))
    }

    // ── Stages ─────────────────────────────────────────────
    stages {

        // ── Stage 1: Checkout ──────────────────────────────
        stage('Checkout') {
            steps {
                echo '📥  Checking out source code...'
                // If connected to a Git repo, Jenkins auto-checks out here.
                // For a local folder job, this step is a no-op — code is already present.
                checkout scm
            }
        }

        // ── Stage 2: Setup Python Environment ─────────────
        stage('Setup') {
            steps {
                echo '🐍  Setting up Python virtual environment...'
                script {
                    if (isUnix()) {
                        sh """
                            ${PYTHON} -m venv ${VENV_DIR}
                            . ${VENV_DIR}/bin/activate
                            pip install --upgrade pip
                            pip install -r requirements.txt
                        """
                    } else {
                        // Windows
                        bat """
                            ${PYTHON} -m venv ${VENV_DIR}
                            call ${VENV_DIR}\\Scripts\\activate.bat
                            pip install --upgrade pip
                            pip install -r requirements.txt
                        """
                    }
                }
            }
        }

        // ── Stage 3: Lint (optional) ───────────────────────
        stage('Lint') {
            steps {
                echo '🔍  Running static analysis...'
                script {
                    if (isUnix()) {
                        sh """
                            . ${VENV_DIR}/bin/activate
                            pip install pyflakes --quiet
                            pyflakes test_feedback_form.py || true
                        """
                    } else {
                        bat """
                            call ${VENV_DIR}\\Scripts\\activate.bat
                            pip install pyflakes --quiet
                            pyflakes test_feedback_form.py || exit 0
                        """
                    }
                }
            }
        }

        // ── Stage 4: Run Selenium Tests ────────────────────
        stage('Test') {
            steps {
                echo '🧪  Running Selenium test cases...'
                script {
                    if (isUnix()) {
                        sh """
                            . ${VENV_DIR}/bin/activate
                            python -m pytest test_feedback_form.py \
                                --junitxml=${REPORT_FILE} \
                                -v \
                                --tb=short
                        """
                    } else {
                        bat """
                            call ${VENV_DIR}\\Scripts\\activate.bat
                            python -m pytest test_feedback_form.py ^
                                --junitxml=${REPORT_FILE} ^
                                -v ^
                                --tb=short
                        """
                    }
                }
            }
            // Always collect results even if tests fail
            post {
                always {
                    echo '📊  Collecting test results...'
                    junit allowEmptyResults: true, testResults: "${REPORT_FILE}"
                }
            }
        }

        // ── Stage 5: Archive Artifacts ─────────────────────
        stage('Archive') {
            steps {
                echo '📦  Archiving test report...'
                archiveArtifacts artifacts: "${REPORT_FILE}", allowEmptyArchive: true
            }
        }
    }

    // ── Post-build actions ─────────────────────────────────
    post {

        success {
            echo """
            ╔══════════════════════════════════════╗
            ║   ✅  BUILD SUCCESSFUL               ║
            ║   All Selenium tests passed!          ║
            ╚══════════════════════════════════════╝
            """
        }

        failure {
            echo """
            ╔══════════════════════════════════════╗
            ║   ❌  BUILD FAILED                   ║
            ║   Check the test report for details.  ║
            ╚══════════════════════════════════════╝
            """
        }

        unstable {
            echo '⚠️  Build is UNSTABLE — some tests failed. Check JUnit report.'
        }

        always {
            echo "🏁  Pipeline finished. Build #${env.BUILD_NUMBER} | ${env.BUILD_URL}"
            // Cleanup virtual environment (optional)
            script {
                if (isUnix()) {
                    sh "rm -rf ${VENV_DIR} || true"
                } else {
                    bat "if exist ${VENV_DIR} rmdir /s /q ${VENV_DIR}"
                }
            }
        }
    }
}
