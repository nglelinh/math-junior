---
layout: thtt_article
title: "Giải đáp thắc mắc (Câu hỏi 1 & Câu hỏi 2)"
slug: "06-giai-dap-thac-mac"
section: "Giải đáp thắc mắc"
author: "THTT"
issue: 372
month: "06"
year: 2008
magazine_pages: "11"
pages: "11"
lang: vi
permalink: /thtt/372/06-giai-dap-thac-mac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/372/photos/banner-giaidap.webp' | relative_url }}" alt="Chuyên mục Giải đáp thắc mắc">
</figure>

## Câu hỏi 1

*(của bạn Nguyễn Thanh Tùng, 12A11, THPT Lương Đắc Bằng, Hoằng Hóa, Thanh Hóa)*

**Bài toán.** *Tìm giá trị của $m$ sao cho phương trình*

$$(m - 2)2^{\log_2^2 x} + (2m - 6)x^{-\log_2 x} - 2(m - 1) = 0 \quad (1)$$

*có hai nghiệm phân biệt thuộc khoảng $\left(\dfrac{1}{2}; 2\right)$.*

Đây là bài toán ra trong đề thi thử Đại học của trường em. Đáp số của một số bạn là $10 \le m < 11$; em và một số bạn khác đều nhất trí rằng đáp số là $9 < m < 10$ và $m = 11$ mới là đúng. Vậy mong tòa soạn cho một cách giải đúng.

**Trả lời.**

Đặt $t = \log_2 x$, thì $x = 2^t$; $x^{-\log_2 x} = 2^{-t^2}$.

Đặt $u = 2^{t^2}$, khi đó PT (1) có dạng

$$(m - 2)u^2 - 2(m + 1)u + (2m - 6) = 0 \quad (2).$$

*(Lưu ý: ở dòng (2) trên bản in có hệ số $-2(m - 1)u$ theo PT (1) sau khi nhân hai vế với $u$, hoặc tương ứng với đề bài gốc có hệ số $(2m + 2)$; dưới đây giữ nguyên lời giải đăng trên Tạp chí.)*

Với $x \in \left(\dfrac{1}{2}; 2\right)$ thì $t \in (-1; 1)$ và $u \in [1; 2)$. Hơn nữa, $u = 2^{t^2}$ là hàm số chẵn theo $t$ nên mỗi $u \in (1; 2)$ sẽ có hai giá trị đối nhau của $t \in (-1; 1)$ và do đó sẽ có hai giá trị của $x \in \left(\dfrac{1}{2}; 2\right)$.

- Với $m = 10$ thì PT (2) ẩn $u$ có hai nghiệm là $1$ và $\dfrac{7}{4}$ đều thuộc $[1; 2)$. Từ đó PT (1) có ba nghiệm thuộc $\left(\dfrac{1}{2}; 2\right)$ (không thỏa mãn).
- Với $m \ne 10$ thì nghiệm của PT (2) (nếu có) luôn khác $1$. Vì vậy bài toán đưa về tìm các giá trị khác $10$ của $m$ để PT (2) có đúng một nghiệm thuộc khoảng $(1; 2)$.
- Nếu $m = 2$ thì PT (2) trở thành $-6u - 2 = 0 \Leftrightarrow u = -\dfrac{1}{3}$ (không thỏa mãn).
- Nếu $m \ne 2$ và $m \ne 10$ thì PT (2) có $\Delta' = -m^2 + 12m - 11$. Xảy ra các trường hợp sau:
  1. PT (2) có nghiệm kép thuộc khoảng $(1; 2)$, tức là
     $$\begin{cases} -m^2 + 12m - 11 = 0 \\ 1 < \dfrac{m + 1}{m - 2} < 2 \end{cases} \Leftrightarrow m = 11.$$
  2. PT (2) có hai nghiệm phân biệt $u_1, u_2$ khác $1$, trong đó có đúng $1$ nghiệm thuộc khoảng $(1; 2)$. Đặt vế trái của (2) là $f(u)$.
     - Nếu $1 < u_1 < u_2 = 2$ thì $\begin{cases} f(2) = 0 \\ 1 < \dfrac{m - 3}{m - 2} < 2 \end{cases}$ không có giá trị $m$ nào thỏa mãn.
     - Nếu $1 < u_1 < 2 < u_2$ hoặc $u_1 < 1 < u_2 < 2$ thì $f(1)f(2) < 0 \Leftrightarrow (m - 9)(m - 10) < 0 \Leftrightarrow 9 < m < 10$.

Vậy các giá trị thỏa mãn điều kiện bài toán là $9 < m < 10$ và $m = 11$. Kết quả của bạn là đúng! Chúc bạn đạt kết quả cao trong các kì thi sắp tới.

## Câu hỏi 2

*(của bạn Trương Thị Hải Yến, 12E, TTGDTX, Hải Dương)*

**Bài toán.** *Có $12$ chiếc bánh ngọt khác nhau. Hỏi có bao nhiêu cách xếp chúng vào $6$ chiếc hộp giống nhau, mỗi hộp có $2$ chiếc bánh?*

- **Cách 1.** Số cách ghép cặp $2$ bánh bằng $C_{12}^2 = 66$. Vì vậy số cách xếp bánh vào $6$ hộp bằng $C_{66}^6 = 9085768$.
- **Cách 2.** Chọn $2$ bánh xếp vào hộp thứ nhất, có $C_{12}^2$ cách. Với mỗi cách chọn bánh vào hộp thứ nhất, có $C_{10}^2$ cách chọn $2$ bánh vào hộp thứ hai. Trừ $4$ bánh đã chọn, có $C_8^2$ cách chọn $2$ bánh vào hộp thứ ba. Trừ $6$ bánh đã chọn, có $C_6^2$ cách chọn $2$ bánh vào hộp thứ tư. Trừ $8$ bánh đã chọn, có $C_4^2$ cách chọn $2$ bánh vào hộp thứ năm. Trừ $10$ bánh đã chọn, có $C_2^2$ cách chọn $2$ bánh vào hộp thứ sáu. Vì khả năng xếp $2$ bánh vào các hộp là như nhau và theo quy tắc nhân, ta có số cách xếp bánh vào $6$ hộp thỏa mãn bài ra là $6C_{12}^2 C_{10}^2 C_8^2 C_6^2 C_4^2 C_2^2 = 44906400$ cách.

Bạn có nhận xét thế nào về hai cách giải trên? *(THTT)*
