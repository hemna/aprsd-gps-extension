#!/usr/bin/env python

"""Tests for `aprsd_gps_extension` package."""

import pytest


@pytest.fixture
def response():
    """Sample pytest fixture.

    See more at: http://doc.pytest.org/en/latest/fixture.html
    """
    # import requests
    # return requests.get('https://github.com/audreyr/cookiecutter-pypackage')


def test_content(response):
    """Sample pytest test function with the pytest fixture as an argument."""
    # from bs4 import BeautifulSoup
    # assert 'GitHub' in BeautifulSoup(response.content).title.string


def test_gps_stats_conforms_to_aprsd_producer_protocol():
    """register_producer() rejects a producer missing is_enabled() on 5.1.0."""
    from aprsd.stats.collector import StatsProducer

    from aprsd_gps_extension.stats import GPSStats

    assert isinstance(GPSStats, StatsProducer)


def test_gps_stats_is_enabled_follows_config():
    """is_enabled() has to report the extension's own config flag."""
    from unittest import mock

    from oslo_config import cfg

    from aprsd_gps_extension.stats import GPSStats

    CONF = cfg.CONF
    with mock.patch.object(CONF.aprsd_gps_extension, "enabled", True):
        assert GPSStats().is_enabled() is True
    with mock.patch.object(CONF.aprsd_gps_extension, "enabled", False):
        assert GPSStats().is_enabled() is False
