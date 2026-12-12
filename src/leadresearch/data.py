"""Bundled about-page fixtures and their true profiles.

Synthetic, varied phrasing. Company 4's HQ is written as "with offices in Tokyo"
rather than "headquartered/based in", which the extractor is expected to miss —
a documented limit, not a hidden failure. Company 3 is missing employees and CEO,
so the eval also checks the extractor returns None instead of inventing them.
"""

from __future__ import annotations

from dataclasses import dataclass

from leadresearch.model import Profile


@dataclass(frozen=True)
class Fixture:
    page: str
    gold: Profile


CORPUS: tuple[Fixture, ...] = (
    Fixture(
        "Acme Robotics is a robotics company headquartered in Boston. Founded in 2012, "
        "the company builds warehouse automation. The team of 340 is led by Dana Reeves.",
        Profile("Acme Robotics", "robotics", "Boston", 2012, 340, "Dana Reeves"),
    ),
    Fixture(
        "Finlytic is a fintech startup based in Berlin. Since 2018 it has served banks "
        "across Europe. CEO Marco Bianchi leads a team of 85 employees.",
        Profile("Finlytic", "fintech", "Berlin", 2018, 85, "Marco Bianchi"),
    ),
    Fixture(
        "GreenLeaf Foods is an organic food company based in Austin. The company was established in 2009.",
        Profile("GreenLeaf Foods", "organic food", "Austin", 2009, None, None),
    ),
    Fixture(
        "DataForge is a data analytics platform with offices in Tokyo. Founded in 2016, "
        "it has 1,200 employees, led by Priya Nair.",
        # hq "Tokyo" is phrased as "offices in" and is expected to be missed
        Profile("DataForge", "data analytics", "Tokyo", 2016, 1200, "Priya Nair"),
    ),
    Fixture(
        "Nimbus Cloud is a cloud infrastructure company headquartered in Dublin. "
        "Established in 2014, the team of 500 is led by Aoife Murphy.",
        Profile("Nimbus Cloud", "cloud infrastructure", "Dublin", 2014, 500, "Aoife Murphy"),
    ),
)
