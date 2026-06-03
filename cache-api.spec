Name:           cache-api
Version:        1.0
Release:        1%{?dist}
Summary:        Caching proxy (Flask) for cache-layer test app
License:        MIT
BuildArch:      noarch
Requires:       python3

%description
Flask proxy that caches backend responses in Redis. Serves GET /user?id=N on port 5000.

%install
mkdir -p %{buildroot}/opt/cache-api
mkdir -p %{buildroot}/etc/cache-api
mkdir -p %{buildroot}/usr/lib/systemd/system
install -m 0644 %{_sourcedir}/cache-api.py      %{buildroot}/opt/cache-api/cache-api.py
install -m 0644 %{_sourcedir}/config.yaml       %{buildroot}/etc/cache-api/config.yaml
install -m 0644 %{_sourcedir}/cache-api.service %{buildroot}/usr/lib/systemd/system/cache-api.service

%files
/opt/cache-api/cache-api.py
%config(noreplace) /etc/cache-api/config.yaml
/usr/lib/systemd/system/cache-api.service

%post
if [ ! -d /opt/cache-api/venv ]; then
    python3 -m venv /opt/cache-api/venv
fi
/opt/cache-api/venv/bin/pip install --upgrade pip >/dev/null
/opt/cache-api/venv/bin/pip install flask redis requests pyyaml >/dev/null
systemctl daemon-reload
systemctl enable cache-api.service
systemctl restart cache-api.service

%preun
if [ $1 -eq 0 ]; then
    systemctl disable --now cache-api.service || true
fi

%postun
if [ $1 -eq 0 ]; then
    rm -rf /opt/cache-api/venv
fi
