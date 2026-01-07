import os
from pathlib import Path

from pipelinewise.logger import Logger

from tests.units.cli.cli_args import CliArgs


# pylint: disable=no-self-use
class TestLogging:
    """
    Unit Tests for PipelineWise Logging functions
    """

    def setup_method(self):
        """Clear logging-related env vars on every test"""
        if 'LOGGING_CONF_FILE' in os.environ:
            del os.environ['LOGGING_CONF_FILE']
        if 'PIPELINEWISE_JSON_LOGS' in os.environ:
            del os.environ['PIPELINEWISE_JSON_LOGS']

    def test_logging_default(self):
        """Debug option should be disabled by default, LOGGING_CONF_FILE"""
        args = CliArgs()
        Logger(debug=args.debug)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_logging_debug(self):
        """Providing debug option should set LOGGING_CONF_FILE env var"""
        args = CliArgs(debug=True)
        Logger(debug=args.debug)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_debug.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_custom_logging_conf(self):
        """Setting custom logging config should keep LOGGING_CONF_FILE"""
        path = os.path.join(Path(__file__).parent, 'logging_custom.conf')
        os.environ['LOGGING_CONF_FILE'] = path

        Logger()
        assert os.environ['LOGGING_CONF_FILE'] == path

    def test_json_logging_true(self):
        """Setting PIPELINEWISE_JSON_LOGS=true should use logging_json.conf"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'true'
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_json.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_json_logging_one(self):
        """Setting PIPELINEWISE_JSON_LOGS=1 should use logging_json.conf"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = '1'
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_json.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_json_logging_yes(self):
        """Setting PIPELINEWISE_JSON_LOGS=yes should use logging_json.conf"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'yes'
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_json.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_json_logging_case_insensitive(self):
        """PIPELINEWISE_JSON_LOGS should be case insensitive"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'TRUE'
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_json.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_json_logging_with_debug(self):
        """JSON logging with debug=True should use logging_json_debug.conf"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'true'
        Logger(debug=True)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging_json_debug.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_custom_logging_overrides_json(self):
        """Custom LOGGING_CONF_FILE should take precedence over JSON mode"""
        custom_path = os.path.join(Path(__file__).parent, 'logging_custom.conf')
        os.environ['LOGGING_CONF_FILE'] = custom_path
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'true'

        Logger()
        assert os.environ['LOGGING_CONF_FILE'] == custom_path

    def test_json_logging_disabled_by_default(self):
        """Without PIPELINEWISE_JSON_LOGS, default logging.conf should be used"""
        if 'PIPELINEWISE_JSON_LOGS' in os.environ:
            del os.environ['PIPELINEWISE_JSON_LOGS']
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)

    def test_json_logging_invalid_value(self):
        """Invalid PIPELINEWISE_JSON_LOGS value should use default logging.conf"""
        os.environ['PIPELINEWISE_JSON_LOGS'] = 'invalid'
        Logger(debug=False)
        path = os.path.join(
            Path(__file__).parent, '..', '..', 'pipelinewise', 'logging.conf'
        )
        assert os.environ['LOGGING_CONF_FILE'] == os.path.abspath(path)
