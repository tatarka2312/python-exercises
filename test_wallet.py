import pytest

from wallet import Wallet


@pytest.fixture
def wallet() -> Wallet:
    return Wallet(100)


def test_deposit(wallet: Wallet) -> None:
    wallet.deposit(50)
    assert wallet.balance == 150


def test_withdraw(wallet: Wallet) -> None:
    wallet.withdraw(30)
    assert wallet.balance == 70


def test_invalid_operations(wallet: Wallet) -> None:
    with pytest.raises(ValueError):
        wallet.deposit(0)

    with pytest.raises(ValueError):
        wallet.withdraw(200)

    with pytest.raises(ValueError):
        Wallet(-5)
