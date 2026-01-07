
.. _logging:

Logging
-------

PipelineWise is generating log files at ``~/.pipelinewise/<TARGET_ID>/<TAP_ID>/log``
from every run started by the ``run_tap`` command. Please check :ref:`running_pipelines`
section for further details how to run tap when you do a data sync.

JSON Logging
~~~~~~~~~~~~

PipelineWise supports JSON-formatted logging output for integration with monitoring tools
and log aggregation systems. To enable JSON logging, set the ``PIPELINEWISE_JSON_LOGS``
environment variable.

**Enabling JSON Logging:**

.. code-block:: bash

    # Any of these values will enable JSON logging (case-insensitive)
    export PIPELINEWISE_JSON_LOGS=true
    export PIPELINEWISE_JSON_LOGS=1
    export PIPELINEWISE_JSON_LOGS=yes

**JSON Output Format:**

When JSON logging is enabled, log entries are output as structured JSON objects containing
the following fields:

- ``asctime``: Timestamp of the log entry
- ``name``: Logger component name (e.g., ``pipelinewise``)
- ``levelname``: Log level (``INFO``, ``DEBUG``, ``ERROR``, etc.)
- ``message``: The log message content

Example JSON log output:

.. code-block:: json

    {"asctime": "2024-01-15 10:30:45,123", "name": "pipelinewise", "levelname": "INFO", "message": "Starting sync for tap-postgres"}

**Debug Mode with JSON Logging:**

JSON logging can be combined with debug mode. When both are enabled, the JSON output
will include DEBUG level messages:

.. code-block:: bash

    export PIPELINEWISE_JSON_LOGS=true
    pipelinewise run_tap --tap my_tap --target my_target --debug

**Priority Order:**

The logging configuration follows this priority order:

1. Custom ``LOGGING_CONF_FILE`` environment variable (highest priority)
2. JSON mode (``PIPELINEWISE_JSON_LOGS``)
3. Debug mode (``--debug`` flag)
4. Default logging configuration

This means that if you have a custom ``LOGGING_CONF_FILE`` set, it will take precedence
over JSON logging mode.

**Integration with Monitoring Tools:**

JSON logging is particularly useful when integrating PipelineWise with log aggregation
and monitoring tools such as:

- Elasticsearch / ELK Stack
- Splunk
- Datadog
- CloudWatch Logs
- Fluentd / Fluent Bit

These tools can parse the structured JSON output to enable advanced filtering, searching,
and alerting based on log fields.

Every log file will match the following pattern: ``<TARGET_ID>-<TAP_ID>-<DATE>_<TIME>.<SYNC_ENGINE>.log.<STATUS>``

Variables:

  * **TARGET_ID**: Unique identifier of the target. This is the ``id`` property from a :ref:`targets_list` YAML.
  * **TAP_ID**: Unique identifier of the tap. This is the ``id`` property from a :ref:`taps_list` YAML.
  * **DATE**: Date when the tap started in ``YYYYMMDD`` format
  * **TIME**: Time when the tap started in ``HH24MMSS`` format
  * **SYNC_ENGINE**: One of ``singer`` or ``fastsync``. Check :ref:`replication_methods` and :ref:`fast_sync_main` section for further details.
  * **STATUS**: One of ``running``, ``failed`` or ``success``


Example:

.. code-block:: bash

    $ ls -lah ~/.pipelinewise/snowflake/fx/log/
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 00:02 snowflake-fx-20190508_000038.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 00:31 snowflake-fx-20190508_003014.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 01:04 snowflake-fx-20190508_010031.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 01:33 snowflake-fx-20190508_013036.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 02:02 snowflake-fx-20190508_020037.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 02:32 snowflake-fx-20190508_023029.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 03:02 snowflake-fx-20190508_030032.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 03:31 snowflake-fx-20190508_033031.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 04:02 snowflake-fx-20190508_040033.fastsync.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 04:04 snowflake-fx-20190508_040222.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 04:30 snowflake-fx-20190508_043015.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 05:01 snowflake-fx-20190508_050035.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 05:31 snowflake-fx-20190508_053030.singer.log.failed
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 06:02 snowflake-fx-20190508_060037.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise  13K May  8 06:33 snowflake-fx-20190508_063032.singer.log.success
    -rw-rw-r-- 1 pipelinewise pipelinewise   8K May  8 07:03 snowflake-fx-20190508_070036.singer.log.running


