from imio.actionspanel.setuphandlers import HiddenProfiles
from imio.actionspanel.testing import IntegrationTestCase
from plone.base.interfaces import INonInstallable
from zope.component import getUtility


class TestHiddenProfiles(IntegrationTestCase):
    def test_getNonInstallableProfiles(self):
        hidden = getUtility(INonInstallable, name="imio.actionspanel")
        self.assertIsInstance(hidden, HiddenProfiles)
        self.assertEqual(
            hidden.getNonInstallableProfiles(), ["imio.actionspanel:uninstall"]
        )
