# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestAssetAccessRights(TransactionCase):
    """On Community, the accounting administrator group does not imply the
    full accounting features group, so it needs its own access rows."""

    def _check_access(self, groups, models_ops):
        login = "asset_" + groups.split(".")[-1]
        user = new_test_user(self.env, login=login, groups=groups)
        env = self.env(user=user, su=False)
        for model, ops in models_ops.items():
            for op in ops:
                self.assertTrue(
                    env[model].has_access(op), f"{groups}: no {op} on {model}"
                )

    def test_account_manager(self):
        self._check_access(
            "base.group_user,account.group_account_manager",
            {
                "account.asset.remove": ("read", "create"),
                "account.asset.compute": ("read", "create"),
                "wiz.asset.move.reverse": ("read", "create"),
                "wiz.account.asset.report": ("read", "create"),
                "account.asset.report": ("read",),
            },
        )

    def test_account_readonly(self):
        self._check_access(
            "base.group_user,account.group_account_readonly",
            {
                "wiz.account.asset.report": ("read", "create"),
                "account.asset.report": ("read",),
            },
        )
