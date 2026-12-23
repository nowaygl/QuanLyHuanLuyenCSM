# QUẢN LÝ CHẤT LƯỢNG HUẤN LUYỆN CHIẾN SĨ MỚI
**Tác giả: Trần Mạnh Cường - Tiểu đoàn 1 - Lữ đoàn 96**

Kho mã nguồn hợp nhất đóng gói tự động trên GitHub cho **3 nền tảng**:
- **PC Windows (`.exe`)**: Đóng gói qua GitHub Actions (`build-pc-windows.yml`) — tải file cài đặt trong mục **Releases**.
- **Android (`.apk`)**: Đóng gói qua GitHub Actions (`build-android-apk.yml`, Gradle 8.5 + Kotlin BOM 1.8.22) — tải file `.apk` trong mục **Releases**.
- **iOS (iPhone / iPad)**: Tự động xuất bản PWA offline qua GitHub Pages (`deploy-ios-pwa.yml`) — mở bằng Safari → **Chia sẻ** → **Thêm vào Màn hình chính** (hoặc build `.ipa` bằng thư mục `ios/`).

## Hướng dẫn đưa lên GitHub
1. Giải nén file ZIP này và đẩy toàn bộ thư mục (bao gồm thư mục ẩn `.github/`) lên repository GitHub mới.
2. Vào **Settings → Pages → Build and deployment → Source** chọn **GitHub Actions** để kích hoạt link cài cho iOS.
3. Vào tab **Actions** để theo dõi 3 quy trình tự động build PC, Android và iOS. Sau khoảng 2–3 phút, vào mục **Releases** để tải file cài đặt `.exe` (PC) và `.apk` (Android).
