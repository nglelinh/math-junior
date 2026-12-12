---
layout: thtt_article
title: "Về bài viết: Sử dụng máy tính cầm tay ... trên TH&TT"
slug: 12-ban-doc-trao-doi-su-dung-may-tinh-cam-tay
section: "Bạn đọc trao đổi"
author: "Mai Hoàn Hảo (HV lớp Lý luận & Phương pháp dạy học bộ môn Toán, K21, ĐH Cần Thơ)"
issue: 467
month: "05"
year: 2016
magazine_pages: "36"
pages: [38]
lang: vi
permalink: /thtt/467/12-ban-doc-trao-doi-su-dung-may-tinh-cam-tay/
---

Ở bài viết "Sử dụng máy tính cầm tay giải phương trình bậc bốn, áp dụng giải phương trình, bất phương trình, hệ phương trình trong kì thi THPT Quốc gia" (đăng trong Tạp chí Toán học và Tuổi trẻ, số 464 (2.2016), trang 30–32), tác giả Vũ Nguyên Duy đã trình bày cách xử lí khi tổng hoặc tích của các nghiệm dò được không phải số hữu tỷ như sau:

> **Thí dụ 2.** Giải phương trình $x^4 + 4x^3 + 3x^2 - 12x - 16 = 0$.
>
> *Nháp:* Dùng máy tính bỏ túi dò được $2$ nghiệm là $-1{,}458692994$ và $1{,}694760971$.
>
> *Nhận xét:* $S_1 = -1{,}458692994 + 1{,}694760971 = 0{,}236067977$. Kết quả trên không phải là số hữu tỷ, nên ta dò số vô tỷ từ $\sqrt{2}$ trở lên và thấy $\sqrt{5} = 2{,}236067977$ suy ra $S_1 = 0{,}236067977 = \sqrt{5} - 2$.
>
> $P_1 = -1{,}458692994 \times 1{,}694760971 = -2{,}472135955$.
>
> *Nhận xét:* Vì $-0{,}236067977 \times 2 = -0{,}472135954$, nên $P_1 = -2{,}472135955 = -2(\sqrt{5} - 2) - 2 = 2 - 2\sqrt{5}$. *(trích trong bài viết)*

Song theo tôi thì đoạn "nên ta dò số vô tỷ từ $\sqrt{2}$ trở lên và thấy... suy ra $S_1 = \dots = \sqrt{5} - 2$", cũng như nhận xét mà tác giả nêu ra sau đó để tìm giá trị đúng của $P_1$ đều chưa thật sự tự nhiên. Nếu gặp bài toán này trong giờ kiểm tra, quả là rất khó cho học sinh (và cả giáo viên) có thể bình tĩnh nghĩ ra được cách xử lí như trên.

Trên thực tế, chúng ta có thể dùng chức năng `MODE 7: TABLE` của máy CASIO fx-570ES (và các loại máy tương đương) để tìm giá trị đúng của $S_1$ và $P_1$ như sau:

- **Tìm giá trị đúng của $S_1 = 0{,}236067977$:**
  - Bấm `MODE`, chọn `7: TABLE`.
  - Nhập vào màn hình $F(X) = (0{,}236067977 + X)^2$.
  - Bấm `=`, máy hỏi `Start?` chọn `1`; bấm `=`, máy hỏi `End?` chọn `10`; bấm `=`, máy hỏi `Step?` chọn `1`; bấm `=`, máy hiện bảng kết quả.
  - Dò trong bảng kết quả này ta thấy với $X = 2$ thì $F(2) = 4{,}999999998 \approx 5$. Vậy $F(2) = 5 \Leftrightarrow (S_1 + 2)^2 = 5 \Rightarrow S_1 = \sqrt{5} - 2$.

- **Tìm giá trị đúng của $P_1 = -2{,}472135955$:**
  - Ta có $P_1 = -2{,}472135955 = -(2 + 0{,}472135955)$.
  - Ta chỉ cần tìm giá trị đúng của $m = 0{,}472135955$.
  - Bấm `MODE`, chọn `7: TABLE`, nhập vào màn hình $F(X) = (0{,}472135955 + X)^2$.
  - Bấm `=`, máy hỏi `Start?` chọn `1`; bấm `=`, máy hỏi `End?` chọn `10`; bấm `=`, máy hỏi `Step?` chọn `1`; bấm `=`, máy hiện bảng kết quả.
  - Dò trong bảng kết quả này ta thấy với $X = 4$ thì $F(4) = 20$. Vậy $F(4) = 20 \Leftrightarrow (m + 4)^2 = 20 \Rightarrow m = \sqrt{20} - 4 = 2\sqrt{5} - 4$.
  - Cho nên $P_1 = -(2 + m) = -(2 + 2\sqrt{5} - 4) = -(-2 + 2\sqrt{5}) = 2 - 2\sqrt{5}$.
