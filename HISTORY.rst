=======
History
=======

1.0.3 (2026-11-28)
------------------

* Add ``is_enabled()`` to ``GPSStats``. aprsd 5.1.0 added that method to the
  ``StatsProducer`` protocol, and ``register_producer()`` rejects a producer
  without it, which aborted ``aprsd server`` at startup when the GPS extension
  was installed and beaconing was enabled.
* Declare a ``test`` extra (``aprsd``, ``pytest``) and use it from tox, so the
  test suite runs on a clean checkout.
* Replace the protocol ``isinstance`` test with a direct ``is_enabled()`` and
  ``register_producer()`` test, which also fails on aprsd releases whose
  ``StatsProducer`` protocol does not require the method yet.

1.0.2 (2026-04-16)
------------------

* Persist GPS beacon settings across restarts.
