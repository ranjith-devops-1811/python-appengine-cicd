stage('Python Setup') {
    steps {
        echo 'Setting up Python virtual environment'

        sh '''
            set -e

            python3 --version

            rm -rf .venv

            python3 -m venv .venv

            .venv/bin/python -m pip install --upgrade pip

            .venv/bin/python -m pip install -r requirements.txt
        '''
    }
}