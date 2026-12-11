---
layout: thtt_article
title: "Về bài toán phương trình tiếp tuyến"
slug: "13-ve-bai-toan-phuong-trinh-tiep-tuyen"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Anh Dũng (Thanh Hóa)"
issue: 297
month: "03"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/297/13-ve-bai-toan-phuong-trinh-tiep-tuyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/297/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Nhiều người đã quen giải các bài toán về phương trình tiếp tuyến bằng hai cách dựa trên cơ sở mệnh đề sau:

**Mệnh đề 1.** *Đường thẳng $y = ax + b$ là tiếp tuyến của đồ thị hàm số $y = f(x)$ tại $x = x_0$ khi và chỉ khi thỏa mãn $1$ trong $2$ điều kiện sau:*
1) $f(x_0) = ax_0 + b$ *và* $f'(x_0) = a$ *(cách 1)*
2) *Phương trình $f(x) = ax + b$ có nghiệm bội $x = x_0$. (cách 2)*

Nói riêng ở cách 2 nếu $f(x) = ax + b$ là phương trình bậc $2$ thì nghiệm bội là nghiệm kép.

Theo "Tài liệu hướng dẫn giảng dạy Toán 12" (sách chỉnh lí hợp nhất 2000 – NXBGD) thì cách 2 MĐ1 là "thiếu cơ sở lí thuyết" và không được dùng. Tuy nhiên nếu chỉ sử dụng cách 1 MĐ1 thì nhiều bài toán dạng này phải sử dụng nhiều thủ thuật biến đổi rất phức tạp.

Hai bài báo "Nhìn lại khái niệm nghiệm kép của phương trình và vấn đề đường cong tiếp xúc với trục hoành" (THTT 5/1998) và "Một số vấn đề về nghiệm bội của phương trình" (THTT 9/1998) đã đề cập dưới dạng tổng quát mối liên hệ giữa "nghiệm bội" và "tiếp xúc". Tuy nhiên trong bài đầu chỉ xét với hàm số đa thức còn bài thứ hai do tính tổng quát của vấn đề nên không tránh khỏi sự phức tạp đối với học sinh phổ thông.

Ta sẽ nghiên cứu cơ sở lí thuyết của cách 2 MĐ1, tức là *phương pháp nghiệm kép* đối với các hàm số đa thức hoặc phân thức hữu tỉ mà cách chứng minh phù hợp với kiến thức toán ở trường phổ thông.

Xét đa thức $P(x) = a_0 x^n + a_1 x^{n-1} + \dots + a_n$. *Ta nói $x = x_0$ là nghiệm bội cấp $k$ của $P(x)$ nếu $P(x) = (x - x_0)^k \cdot Q(x)$, trong đó $k > 1$, $k \in \mathbb{N}$ và $Q(x)$ là đa thức thỏa mãn $Q(x_0) \ne 0$ ($Q(x)$ có thể là hằng số).* Ta gọi tắt $x_0$ là nghiệm bội của $P(x)$ khi không cần chỉ ra số $k$. Nghiệm bội cấp $2$ gọi là nghiệm kép của đa thức.

Dễ dàng chứng minh rằng:

**Mệnh đề 2.** *Đa thức $P(x)$ có nghiệm bội $x_0$ khi và chỉ khi $P(x_0) = 0$ và $P'(x_0) = 0$.*

Từ đó theo cách 1 MĐ1 ta có ngay:

**Mệnh đề 3.** *Đường thẳng $(d)$ với phương trình $y = ax + b$ là tiếp tuyến của đồ thị $(C_1)$ của hàm số $y = P(x)$ tại điểm $x = x_0$ khi và chỉ khi phương trình $P(x) - (ax + b) = 0$ có nghiệm bội $x = x_0$.*

Bây giờ ta xét tiếp tuyến của đồ thị hàm số $y = \dfrac{U(x)}{V(x)}$.

**Mệnh đề 4.** *Đường thẳng $(d)$ với phương trình $y = ax + b$ là tiếp tuyến của đồ thị $(C_2)$ của hàm số $y = \dfrac{U(x)}{V(x)}$ tại điểm $x = x_0$ khi và chỉ khi phương trình $U(x) - (ax + b)V(x) = 0$ với $V(x_0) \ne 0$ có nghiệm bội $x = x_0$.*

**Chứng minh:**
Xét đa thức $P(x) = U(x) - axV(x) - bV(x)$.

a) Giả sử đa thức $P(x)$ có nghiệm bội $x = x_0$ thì $P(x_0) = 0$ và $P'(x_0) = 0$ theo MĐ2. Từ đó có:
$$U(x_0) = ax_0 V(x_0) + bV(x_0) \qquad (1)$$
$$U'(x_0) - ax_0 V'(x_0) - aV(x_0) - bV'(x_0) = 0. \qquad (2)$$
Nhân $2$ vế của $(2)$ với $V(x_0) \ne 0$ ta được:
$$V(x_0)U'(x_0) - V'(x_0)\big(ax_0 V(x_0) + bV(x_0)\big) = aV^2(x_0). \qquad (3)$$
Thay $(1)$ vào $(3)$ ta có:
$$V(x_0)U'(x_0) - U(x_0)V'(x_0) = aV^2(x_0) \quad \text{hay} \quad \frac{V(x_0)U'(x_0) - U(x_0)V'(x_0)}{V^2(x_0)} = a. \qquad (4)$$
Từ $(1)$ và $(4)$ có $y(x_0) = ax_0 + b$ và $y'(x_0) = a$, do đó $(d)$ là tiếp tuyến của $(C_2)$ theo cách 1 MĐ1.

b) Giả sử $(d)$ là tiếp tuyến của $(C_2)$ tại $x = x_0$, thế thì $V(x_0) \ne 0$ và có $\dfrac{U(x_0)}{V(x_0)} = ax_0 + b$, $y'(x_0) = a$. Từ đó có $(1)$ và $(4)$ rồi lần lượt suy ra $(3)$ và $(2)$, nên $P(x_0) = 0$ và $P'(x_0) = 0$. Áp dụng MĐ2 có điều phải chứng minh.

Bây giờ áp dụng MĐ4 vào xét hàm số
$$f(x) = \frac{ax^2 + bx + c}{a'x + b'} \quad (5) \qquad \text{và} \qquad f(x) = \frac{ax + b}{a'x + b'} \quad (6)$$
được:

**Mệnh đề 5.** *Đường thẳng $y = ax + b$ là tiếp tuyến của đồ thị hàm số $y = f(x)$ tại điểm $x = x_0$ với $f(x)$ có dạng $(5)$ hoặc $(6)$ khi và chỉ khi phương trình $f(x) - (ax + b) = 0$ là phương trình bậc $2$ có nghiệm kép $x = x_0$.*

**Ví dụ.** *Cho hàm số $y = \dfrac{x^2 + 1}{x}$ có đồ thị $(C)$. Tìm tập hợp các điểm $M$ mà từ đó kẻ được $2$ tiếp tuyến tới $(C)$ vuông góc với nhau.*

**Giải:** Giả sử $M(x_0, y_0)$ là điểm bất kì trên mặt phẳng tọa độ $Oxy$, phương trình đường thẳng $(d)$ qua $M$ là: $y = a(x - x_0) + y_0$.

Để tìm hoành độ giao điểm giữa $(C)$ và $(d)$ ta xét phương trình $\dfrac{x^2 + 1}{x} = a(x - x_0) + y_0$, hay
$$(a - 1)x^2 - (ax_0 - y_0)x - 1 = 0. \qquad (*)$$
Đường thẳng $(d)$ là tiếp tuyến của $(C) \iff$ phương trình $(*)$ có nghiệm kép $\iff a \ne 1$ và $\Delta = 0$ (lưu ý $a = 1$ là hệ số góc của tiệm cận xiên).

Ta có $\Delta = (ax_0 - y_0)^2 + 4(a - 1) = x_0^2 a^2 - 2(x_0 y_0 - 2)a + y_0^2 + 4$.

Qua $M$ kẻ được $2$ tiếp tuyến tới $(C)$ vuông góc với nhau $\iff$ phương trình $\Delta = 0$ có $2$ nghiệm $a_1, a_2$ thỏa mãn $a_1 a_2 = -1 \iff$ điều kiện sau thỏa mãn: $x_0 \ne 0$, $\dfrac{y_0^2 + 4}{x_0^2} = -1$ *(lưu ý: để $a_1 a_2 = -1$ thì thực chất $x^2 + y^2$ hay sai dấu? Trong bản in gốc trang 23 tác giả viết $\Delta = (ax_0 - y_0)^2 + 4(a - 1)$ nên tích nghiệm là $\dfrac{y_0^2 - 4}{x_0^2} = -1 \implies x_0^2 + y_0^2 = 4$, bản in gốc gõ nhầm $+4$ thành $-4$ ở dòng giữa rồi vẫn kết luận đúng $x_0^2 + y_0^2 = 4$)*.

Vậy tập hợp $M$ phải tìm là đường tròn $x^2 + y^2 = 4$ trừ các giao điểm của đường tròn với $2$ đường tiệm cận (do các điều kiện $x_0 \ne 0$ và $a \ne 1$).

**Lưu ý:**
- Đối với loại toán trên nếu không sử dụng phương pháp "nghiệm bội" thì cách giải sẽ khá phức tạp.
- Cách giải trên không phải là mới nhưng theo "Tài liệu hướng dẫn giảng dạy Toán Giải tích 12" thì "Giáo viên không nên dạy cho học sinh cách làm ấy" (tr. 34).

**Ý kiến đề xuất:** Trong chương trình phổ thông nên chấp nhận phương pháp "nghiệm bội" khi giải các bài toán về phương trình tiếp tuyến đối với các hàm số đa thức và phân thức hữu tỉ.
