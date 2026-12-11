---
layout: thtt_article
title: "Sai lầm ở đâu? — Giải đáp số 558 & Bài toán xác suất"
slug: "13-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "KIHIVI & Đường Đức Hào"
issue: 562
month: 4
year: 2024
magazine_pages: "47, 46"
lang: vi
permalink: /thtt/562/13-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/562/photos/sec-sailam.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Kết quả đã đúng chưa? *(Đề đăng trên TH&TT số 558, tháng 12 năm 2023)*

**Phân tích sai lầm.** Lời giải có thiếu sót không tìm điều kiện để hàm số xác định trên miền $(0; +\infty)$ do đó $m \in \left[0; \dfrac{3}{2}\right]$ không là giá trị cần tìm, do đó kết quả chưa đúng.

**Lời giải đúng như sau.** Hàm số xác định trên miền $(0; +\infty)$ thì $m - 1 \le 0 \Leftrightarrow m \le 1$.
Với $\forall x > 0$ ta có:
$$y' = \frac{x^2 - 2(m - 1)x - 3m^2 + 4m + 1}{(x + 1 - m)^2} = \frac{f(x)}{(x + 1 - m)^2}.$$
Để hàm số đồng biến trên $(0; +\infty)$ thì $f(x) \ge 0,\; \forall x > 0$. $f(x)$ có $\Delta' = 4m^2 - 6m = 2m(2m - 3)$.

- Nếu $\Delta' \le 0 \Leftrightarrow 0 \le m \le \dfrac{3}{2}$ thì $f(x) \ge 0,\; \forall x \Rightarrow f(x) \ge 0,\; \forall x > 0 \Rightarrow m \in [0; 1]$ là giá trị cần tìm $(1)$.
- Nếu $\Delta' > 0 \Leftrightarrow \left[\begin{array}{l} m < 0 \\ m > \dfrac{3}{2} \end{array}\right. \Leftrightarrow m < 0$ (vì $m \le 1$) thì $f(x)$ có nghiệm $x_1, x_2$ ($x_1 < x_2$). Khi đó:
$$f(x) \ge 0,\; \forall x > 0 \Leftrightarrow f(x) \text{ có nghiệm thỏa mãn } x_1 < x_2 \le 0 \Leftrightarrow \begin{cases} m < 0 \\ S = 2(1 - m) > 0 \\ P = -3m^2 + 4m + 1 \ge 0 \end{cases}$$
$$\Leftrightarrow \begin{cases} m < 0 \\ \dfrac{2 - \sqrt{7}}{3} \le m \le \dfrac{2 + \sqrt{7}}{3} \end{cases} \Leftrightarrow \frac{2 - \sqrt{7}}{3} \le m < 0 \quad (2).$$

Từ $(1)$ và $(2)$ ta có giá trị $m$ cần tìm là:
$$\frac{2 - \sqrt{7}}{3} \le m \le 1.$$

*Nhận xét (KIHIVI):* Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã phát hiện được sai lầm và đưa ra lời giải đúng.

---

### Bài toán xác suất *(Đề kỳ này)*

Trong giờ luyện tập thầy giáo ra đề toán như sau:

**Bài toán.** *Có $14$ học sinh nam (Tổ $1$ có $8$ học sinh, Tổ $2$ có $6$ học sinh) và $16$ học sinh nữ (Tổ $1$ có $7$ học sinh, Tổ $2$ có $9$ học sinh). Chọn ngẫu nhiên $6$ học sinh trong $2$ tổ, mỗi tổ $3$ học sinh. Tính xác suất để số học sinh được chọn hoặc toàn nam hoặc toàn nữ?*

Sau một thời gian làm bài bạn **Minh** xung phong lên bảng. Sau đây là lời giải của Minh:
- Tổng số học sinh trong hai tổ là $14 + 16 = 30$, chọn $6$ học sinh trong $30$ học sinh nên $n(\Omega) = C_{30}^6$.
- Gọi $A$ là biến cố cần tính xác suất.
- Gọi $A_1$: "Số học sinh được chọn toàn nam", do việc chọn $6$ học sinh nam trong $14$ học sinh nam nên $n(A_1) = C_{14}^6$.
- Gọi $A_2$: "Số học sinh được chọn toàn nữ", do việc chọn $6$ học sinh nữ trong $16$ học sinh nữ nên $n(A_2) = C_{16}^6$.
- Do đó:
$$P(A) = \frac{n(A_1) + n(A_2)}{n(\Omega)} = \frac{C_{14}^6 + C_{16}^6}{C_{30}^6} = \frac{121}{6525}!$$

Minh trình bày xong thì **Xuân** lại có lời giải khác:
- Tổng số học sinh trong hai tổ là $14 + 16 = 30$, chọn $6$ học sinh trong $30$ học sinh nên $n(\Omega) = C_{30}^6$.
- Gọi $A$ là biến cố cần tính xác suất.
- Gọi $A_1$: "Số học sinh được chọn toàn nam", do việc chọn $3$ học sinh trong $8$ học sinh nam tổ $1$ và $3$ học sinh trong $6$ học sinh nam tổ $2$ nên $n(A_1) = C_8^3 \cdot C_6^3$.
- Gọi $A_2$: "Số học sinh được chọn toàn nữ", do việc chọn $3$ học sinh trong $7$ học sinh nữ tổ $1$ và $3$ học sinh trong $9$ học sinh nữ tổ $2$ nên $n(A_2) = C_7^3 \cdot C_9^3$.
- Do đó:
$$P(A) = \frac{n(A_1) + n(A_2)}{n(\Omega)} = \frac{C_8^3 \cdot C_6^3 + C_7^3 \cdot C_9^3}{C_{30}^6} = \frac{4}{585}.$$

Sau khi hai bạn trình bày xong thấy trong lớp có rất nhiều ý kiến khác nhau và nhiều em còn băn khoăn về cả hai lời giải. Thầy giáo đang chuẩn bị giải thích và đưa ra kết quả thì trống trường báo hiệu hết giờ!

*Mong các bạn hãy làm sáng tỏ những điều mà hai bạn Minh và Xuân trình bày để giải đáp cho các bạn đang băn khoăn.*

*Đường Đức Hào (GV THPT Hương Khê, Hà Tĩnh)*
