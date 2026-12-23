# Cài đặt trên iPhone / iPad (iOS)

## Cách 1: Cài trực tiếp không cần máy Mac (Khuyên dùng — 30 giây)
1. Đẩy mã nguồn lên GitHub và bật **Settings → Pages → Source: GitHub Actions**.
2. Workflow **Deploy iOS PWA (GitHub Pages)** sẽ tự tạo đường link dạng `https://<ten-tai-khoan>.github.io/<ten-repo>/`.
3. Mở link đó bằng **Safari** trên iPhone/iPad → bấm nút **Chia sẻ (Share)** → chọn **Thêm vào Màn hình chính (Add to Home Screen)**.
4. Phần mềm sẽ hiện biểu tượng logo Lữ đoàn 96 trên màn hình chính và **chạy offline hoàn toàn** không cần mạng.

## Cách 2: Đóng gói file .ipa bằng Xcode (nếu có máy Mac)
```bash
cd ios
npm install
npx cap add ios
npx cap sync ios
npx cap open ios
```
