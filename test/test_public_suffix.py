import pytest

from src import checker_set, checker_trie
from src.checker import Checker
from src.domain import DomainResult


@pytest.fixture(
    scope='module', params=[checker_set.ETLDChecker, checker_trie.ETLDChecker]
)
def checker(request: pytest.FixtureRequest) -> Checker:
    checker = request.param()
    checker.initialize_from_file('test/list.dat')
    return checker


@pytest.mark.parametrize('domain', ['COM', 'Airline.AERO', 'test.ck'])
def test_public_suffix(checker: Checker, domain: str) -> None:
    result = checker.check(domain)
    assert not result.is_valid
    assert result.data is None
    assert result.public_suffix == domain.lower()


@pytest.mark.parametrize('domain', ['unknownsuffix', '.com', 'example..com'])
def test_invalid_input(checker: Checker, domain: str) -> None:
    assert checker.check(domain) == DomainResult(is_valid=False, data=None)


@pytest.mark.parametrize('domain', ['example.airline.aero', 'www.ck'])
def test_registrable_domain(checker: Checker, domain: str) -> None:
    result = checker.check(domain)
    assert result.is_valid
    assert result.data is not None
    assert result.data.root_domain == domain
    assert result.public_suffix is None
