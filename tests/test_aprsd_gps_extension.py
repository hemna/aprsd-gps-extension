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


def test_gps_stats_is_enabled():
    """aprsd >= 5.1.0 rejects a stats producer without is_enabled()."""
    from aprsd.stats.collector import Collector

    from aprsd_gps_extension.stats import GPSStats

    assert GPSStats().is_enabled() is True
    Collector().register_producer(GPSStats)
    Collector().unregister_producer(GPSStats)
