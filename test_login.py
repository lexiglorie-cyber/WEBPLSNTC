#!/usr/bin/env python
"""Test login flow for enrolled user"""
import urllib.request
import urllib.parse
import http.cookiejar
import urllib.error

# Setup to NOT follow redirects
class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    def http_error_302(self, req, fp, code, msg, headers):
        result = urllib.error.HTTPError(req.full_url, code, msg, headers, fp)
        result.headers = headers
        raise result

cookie_jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(
    urllib.request.HTTPCookieProcessor(cookie_jar),
    NoRedirectHandler()
)

# Test login for enrolled user
login_url = 'http://127.0.0.1:5000/login'
login_data = urllib.parse.urlencode({
    'username': 'testuser2026',
    'password': 'password123'
}).encode('utf-8')

try:
    response = opener.open(login_url, login_data)
    print(f"❌ No redirect! Status: {response.status}")
except urllib.error.HTTPError as e:
    if e.code in [301, 302, 303, 307, 308]:
        redirect_url = e.headers.get('Location')
        print(f"✅ Redirect Status: {e.code}")
        print(f"✅ Location Header: {redirect_url}")
        
        if '/students-dashboard' in redirect_url:
            print(f"✅✅✅ SUCCESS! User IS ENROLLED and redirected to students-dashboard")
        elif '/enrollment' in redirect_url:
            print(f"⚠️ User redirected to enrollment (not yet enrolled)")
        else:
            print(f"❓ Unexpected redirect: {redirect_url}")
    else:
        print(f"❌ Error: {e.code} {e.msg}")


