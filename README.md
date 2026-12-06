<<<<<<< HEAD
# Sobel_Laplacian_Detect
PHÁT HIỆN BIÊN TỪ ẢNH WEBCAM BẰNG LAPLACIAN VÀ SOBEL
=======
# Webcam Edge Detection: Sobel & Laplacian

Ứng dụng Python xử lý video trực tiếp từ webcam và so sánh hai phương pháp phát hiện biên **Sobel** và **Laplacian** bằng OpenCV.

## Tính năng

- Đọc video trực tiếp từ webcam.
- Hiển thị ảnh gốc, kết quả Sobel và kết quả Laplacian cạnh nhau.
- Hiển thị luồng xử lý trên từng khung: ảnh xám, Gaussian Blur và phép toán phát hiện biên.
- Có thanh trượt để thay đổi ngưỡng của từng thuật toán và mức Gaussian Blur.
- Hiển thị camera đang dùng, độ phân giải frame, độ phân giải xử lý, tham số và FPS.
- Xử lý trường hợp không mở được camera; giải phóng camera khi thoát.

## Công nghệ

- Python 3
- OpenCV (`opencv-python`)
- NumPy

## Yêu cầu

- Python 3 đã được cài đặt.
- Webcam được kết nối và hệ điều hành đã cấp quyền truy cập camera cho Python/Terminal.

## Cài đặt và chạy

Mở Terminal trong thư mục dự án:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python main.py
```

Nếu PowerShell chặn kích hoạt môi trường ảo, có thể gọi trực tiếp Python trong môi trường ảo:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

## Tùy chọn dòng lệnh

```text
python main.py --camera 0 --width 640 --height 480
```

| Tùy chọn | Mặc định | Mô tả |
|---|---:|---|
| `--camera` | `0` | Chỉ số thiết bị camera. Thử `1` nếu camera mặc định không mở được. |
| `--width` | `640` | Chiều rộng frame yêu cầu từ webcam. |
| `--height` | `480` | Chiều cao frame yêu cầu từ webcam. |

Webcam có thể không hỗ trợ đúng độ phân giải yêu cầu; chương trình sẽ sử dụng frame mà thiết bị thực tế trả về.

## Điều khiển

- **Sobel threshold**: ngưỡng để chuyển độ lớn gradient thành ảnh biên nhị phân.
- **Laplacian threshold**: ngưỡng áp dụng lên trị tuyệt đối của đáp ứng Laplacian.
- **Gaussian blur (0=off)**: `0` tắt làm mờ; giá trị lớn hơn chọn kernel Gaussian có kích thước lẻ `2 × giá trị + 1`.
- Nhấn **q** hoặc **Esc** để thoát.

## Quy trình xử lý

```text
Webcam frame
    ├── Hiển thị ảnh gốc
    └── Thu nhỏ về kích thước panel → ảnh xám → Gaussian Blur (tùy chọn)
            ├── Sobel Gx, Gy → độ lớn gradient → ngưỡng nhị phân
            └── Laplacian → trị tuyệt đối → ngưỡng nhị phân
```

Sobel ước lượng đạo hàm bậc nhất theo hai hướng (`Gx`, `Gy`), còn Laplacian sử dụng đạo hàm bậc hai. Laplacian thường nhạy với nhiễu hơn, vì vậy Gaussian Blur và ngưỡng có thể ảnh hưởng đáng kể đến kết quả. Hai nhánh dùng chung frame và bước tiền xử lý để hỗ trợ so sánh trực quan.

Để giảm tải cho xử lý thời gian thực, ảnh được thu nhỏ về chiều rộng panel trước khi áp dụng các toán tử. Vì vậy, chi tiết biên nhỏ có thể không xuất hiện như khi xử lý ở độ phân giải đầy đủ.

## Cấu trúc dự án

```text
Sobel_&_Laplacian_Detect/
├── main.py           # Vòng lặp webcam, thuật toán và hiển thị
├── requirements.txt  # Các thư viện Python cần cài
├── README.md         # Hướng dẫn dự án
└── .gitignore        # Các tệp không đưa lên Git
```

## Xử lý sự cố

- **Không mở được webcam**: đóng ứng dụng khác đang sử dụng camera, kiểm tra quyền truy cập hoặc thử `python main.py --camera 1`.
- **Không thấy cửa sổ hoặc cửa sổ không phản hồi**: chạy chương trình trong môi trường desktop có hỗ trợ cửa sổ OpenCV; nhấn vào cửa sổ rồi bấm `q` hoặc `Esc`.
- **Ảnh có quá nhiều hoặc quá ít biên**: điều chỉnh các thanh trượt ngưỡng và Gaussian Blur. Mức phù hợp phụ thuộc vào ánh sáng, webcam và cảnh đang quan sát.
- **FPS thấp**: giảm độ phân giải webcam bằng `--width` và `--height`.

## Giới hạn hiện tại

- Chương trình xử lý và hiển thị; chưa lưu ảnh hoặc video đầu ra.
- FPS phụ thuộc vào camera, máy tính, độ phân giải và tham số xử lý.
- Kết quả trực quan phụ thuộc đáng kể vào ánh sáng và ngưỡng được chọn.

## Tác giả

**Nông Ngọc Long** — 20232921  
Đề tài học phần: Xử lý ảnh và thị giác máy tính

## Giấy phép

Chưa chỉ định giấy phép. Nếu muốn người khác sử dụng, chỉnh sửa hoặc phân phối repo, hãy chọn và thêm một giấy phép phù hợp trước khi công bố.
>>>>>>> 16af3cc (Initial webcam edge detection project)
