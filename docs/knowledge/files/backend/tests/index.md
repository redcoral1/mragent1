# backend/tests/

* [__init__.py](/files/backend/tests/__init__.py.md) - Package init.
* [conftest.py](/files/backend/tests/conftest.py.md) - This module configures backend pytest startup, database isolation and restoration, timeout hooks, and shared application and database fixtures.
* [test_auth.py](/files/backend/tests/test_auth.py.md) - Tests authentication helpers and API behavior for password and token handling, signup, login, and logout.
* [test_auth_integration.py](/files/backend/tests/test_auth_integration.py.md) - This module tests authentication integration behavior, including refresh-token storage, protected-route authorization, password handling, token expiry, and…
* [test_password_reset.py](/files/backend/tests/test_password_reset.py.md) - This module tests password-reset request and confirmation endpoints, including token storage, expiry, reuse prevention, and related security behavior.
* [test_report_journey.py](/files/backend/tests/test_report_journey.py.md) - This module tests end-to-end user journeys for signing up, creating reports, listing and retrieving them, and enforcing user isolation and pagination.
* [test_reports.py](/files/backend/tests/test_reports.py.md) - Tests report-request creation, listing, retrieval, authorization, filtering, pagination, and response fields through the reports API.
* [test_zz_api_smoke.py](/files/backend/tests/test_zz_api_smoke.py.md) - This module smoke-tests that the application imports and that parameter-free API GET routes respond without server errors while external network access is…
