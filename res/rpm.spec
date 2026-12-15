Name:       did_remote
Version:    1.5.5
Release:    0
Summary:    RPM package
License:    GPL-3.0
URL:        https://did_remote.com
Vendor:     did_remote <info@did_remote.com>
Requires:   gtk3 libxcb libXfixes alsa-lib libva2 gstreamer1-plugins-base
Recommends: libayatana-appindicator-gtk3 libxdo

# https://docs.fedoraproject.org/en-US/packaging-guidelines/Scriptlets/

%description
The best open-source remote desktop client software, written in Rust.

%prep
# we have no source, so nothing here

%build
# we have no source, so nothing here

%global __python %{__python3}

%install
mkdir -p %{buildroot}/usr/bin/
mkdir -p %{buildroot}/usr/share/did_remote/
mkdir -p %{buildroot}/usr/share/did_remote/files/
mkdir -p %{buildroot}/usr/share/icons/hicolor/256x256/apps/
mkdir -p %{buildroot}/usr/share/icons/hicolor/scalable/apps/
install -m 755 $HBB/target/release/did_remote %{buildroot}/usr/bin/did_remote
install $HBB/libsciter-gtk.so %{buildroot}/usr/share/did_remote/libsciter-gtk.so
install $HBB/res/did_remote.service %{buildroot}/usr/share/did_remote/files/
install $HBB/res/128x128@2x.png %{buildroot}/usr/share/icons/hicolor/256x256/apps/did_remote.png
install $HBB/res/scalable.svg %{buildroot}/usr/share/icons/hicolor/scalable/apps/did_remote.svg
install $HBB/res/did_remote.desktop %{buildroot}/usr/share/did_remote/files/
install $HBB/res/did_remote-link.desktop %{buildroot}/usr/share/did_remote/files/

%files
/usr/bin/did_remote
/usr/share/did_remote/libsciter-gtk.so
/usr/share/did_remote/files/did_remote.service
/usr/share/icons/hicolor/256x256/apps/did_remote.png
/usr/share/icons/hicolor/scalable/apps/did_remote.svg
/usr/share/did_remote/files/did_remote.desktop
/usr/share/did_remote/files/did_remote-link.desktop
/usr/share/did_remote/files/__pycache__/*

%changelog
# let's skip this for now

%pre
# can do something for centos7
case "$1" in
  1)
    # for install
  ;;
  2)
    # for upgrade
    systemctl stop did_remote || true
  ;;
esac

%post
cp /usr/share/did_remote/files/did_remote.service /etc/systemd/system/did_remote.service
cp /usr/share/did_remote/files/did_remote.desktop /usr/share/applications/
cp /usr/share/did_remote/files/did_remote-link.desktop /usr/share/applications/
systemctl daemon-reload
systemctl enable did_remote
systemctl start did_remote
update-desktop-database

%preun
case "$1" in
  0)
    # for uninstall
    systemctl stop did_remote || true
    systemctl disable did_remote || true
    rm /etc/systemd/system/did_remote.service || true
  ;;
  1)
    # for upgrade
  ;;
esac

%postun
case "$1" in
  0)
    # for uninstall
    rm /usr/share/applications/did_remote.desktop || true
    rm /usr/share/applications/did_remote-link.desktop || true
    update-desktop-database
  ;;
  1)
    # for upgrade
  ;;
esac
