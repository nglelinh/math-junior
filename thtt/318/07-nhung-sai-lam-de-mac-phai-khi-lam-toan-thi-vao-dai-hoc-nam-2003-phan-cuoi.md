---
layout: thtt_article
title: "Những sai lầm dễ mắc phải khi làm toán thi vào đại học năm 2003 (Phần cuối)"
slug: "07-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003-phan-cuoi"
section: "Chuẩn bị thi vào đại học"
author: "Bùi Quang Trường (ĐH Xây dựng Hà Nội)"
issue: 318
month: "12"
year: 2003
magazine_pages: "8–9"
pages: "8–9"
lang: vi
permalink: /thtt/318/07-nhung-sai-lam-de-mac-phai-khi-lam-toan-thi-vao-dai-hoc-nam-2003-phan-cuoi/
---

*(Tiếp theo kì trước)*

### VII. Tìm giá trị lớn nhất và giá trị nhỏ nhất của hàm số

Đề khối B và khối D có các bài khá hay thuộc loại này.

**7.1. Đề:** *Tìm giá trị lớn nhất (GTLN) và giá trị nhỏ nhất (GTNN) của hàm số $y = \dfrac{x + 1}{\sqrt{x^2 + 1}}$ trên đoạn $[-1, 2]$* (khối D).

**Phân tích.** Lời giải chính tắc cho bài toán này là tính đạo hàm $y'$. Cho $y' = 0$ tìm được điểm tới hạn có hoành độ $x = 1$. So sánh $y(1)$, $y(-1)$, $y(2)$ suy ra $\max y = y(1) = \sqrt{2}$; $\min y = y(-1) = 0$.

Cũng có thể giải bằng phương pháp tìm miền giá trị của hàm $y$ (sau khi đã nhận xét: với $x \ge -1$ thì $y \ge 0$) để PT ẩn $x$ có nghiệm. Lưu ý rằng cách giải này rất đơn giản, dễ hiểu, không cần tính đạo hàm, nhưng phải chú ý là GTLN, GTNN phải xảy ra tại các giá trị $x$ thuộc vào khoảng đang xét.

Ở dạng toán này cần phải cảnh giác với các hàm số phân thức! Trong bài trên, $\sqrt{x^2 + 1} > 0$, $\forall x \in \mathbb{R}$ và hàm số liên tục trong $[-1, 2]$ mới có thể giải như vậy. Nếu chẳng hạn phải tìm GTLN, GTNN của hàm số $y = \dfrac{x + 1}{\sqrt{x^2 - \frac{1}{4}}}$ trên $[-1, 2]$ thì cần phải lập bảng biến thiên vì hàm số không liên tục trong đoạn đang xét. Nhiều thí sinh đã vấp trước dạng toán này trong các kì thi vào Đại học khi giải như trên.

**7.2. Đề:** *Tìm GTLN, GTNN của hàm số $y = x + \sqrt{4 - x^2}$* (khối B).

**Phân tích:** Một số thí sinh đã đưa ra lời giải "rất gọn" như sau: Coi $y$ là tham số, có $\sqrt{4 - x^2} = y - x$ nên $4 - x^2 = y^2 - 2xy + x^2 \Leftrightarrow 2x^2 - 2yx + y^2 - 4 = 0$. Để tồn tại $x$ phải có
$$\Delta' = y^2 - 2(y^2 - 4) \ge 0 \Leftrightarrow -2\sqrt{2} \le y \le 2\sqrt{2}.$$
Từ đó $\max y = 2\sqrt{2}$; $\min y = -2\sqrt{2}$ `(??)`

Lời giải nêu trên có ba thiếu sót:

Thứ nhất, khi tìm GTLN, GTNN của hàm số $y$ đã không tìm tập xác định của hàm số đó. Tập xác định của hàm số này là $[-2, 2]$.

Thứ hai, không chỉ ra những giá trị của $x$ để hàm $y$ đạt GTLN, GTNN. Một số thí sinh cho rằng $y = \pm 2\sqrt{2}$ xảy ra khi và chỉ khi $\Delta' = 0$ hay $x = \dfrac{y}{2}$. Suy ra $\max y = 2\sqrt{2}$ khi $x = \sqrt{2}$ (thuộc tập xác định $[-2, 2]$); $\min y = -2\sqrt{2}$ khi $x = -\sqrt{2}$ (cũng thuộc tập xác định đang xét). Đây là thiếu sót thứ 3 dẫn tới sai lầm. Phép biến đổi từ $\sqrt{4 - x^2} = y - x$ đến $4 - x^2 = y^2 - 2yx + x^2$ đã thiếu ĐK $y - x \ge 0$ hay $y \ge x$. Giá trị $y(-\sqrt{2}) = -2\sqrt{2}$ không thỏa mãn ĐK này. Vậy $y(\sqrt{2}) = 2\sqrt{2}$ là GTLN, còn $y(-2) = -2$ là GTNN. Như vậy, việc xem $y$ là tham số rồi xét ĐK để PT bậc hai (ẩn $x$) có nghiệm không chắc cho kết quả đúng. Lời giải đúng cho việc tìm cực trị của hàm có những điểm không xác định là tìm chính xác miền xác định của hàm $y$, sau đó sử dụng công cụ đạo hàm để tìm các điểm tới hạn, so sánh cực trị với giá trị hàm tại các điểm đầu mút.

### VIII. Tích phân

**Đề:** *Tính $I = \displaystyle\int_0^2 |x^2 - x|\,dx$* (khối D).

**Phân tích:** Có thí sinh nhầm là
$$I = \int_0^2 |x^2 - x|\,dx = \left|\int_0^2 (x^2 - x)\,dx\right| \quad \text{(??)}$$
hoặc
$$I = \int_0^2 |x^2 - x|\,dx = \int_0^2 (|x^2| - |x|)\,dx \quad \text{(??)}$$

Khi lấy tích phân của hàm giá trị tuyệt đối, cần xét dấu của hàm để bỏ được dấu giá trị tuyệt đối. Các thao tác là: *Tìm nghiệm – tách cận – khử dấu giá trị tuyệt đối*. Cụ thể như sau:

$f(x) = x^2 - x = x(x - 1) \ge 0$ khi $x \le 0$ hoặc $x \ge 1$ và $f(x) < 0$ khi $0 < x < 1$. Từ đó
$$I = \int_0^1 |x^2 - x|\,dx + \int_1^2 |x^2 - x|\,dx = \int_0^1 -(x^2 - x)\,dx + \int_1^2 (x^2 - x)\,dx = 1.$$

Trên đây là một số sai lầm ở một số dạng toán trong kì thi tuyển sinh vào Đại học năm 2003 mà một số thí sinh gặp phải. Chúc các bạn đạt nguyện vọng trong kì thi sắp tới.
