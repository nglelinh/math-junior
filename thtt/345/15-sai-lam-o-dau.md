---
layout: thtt_article
title: "Giải đáp «Chấm bài kiểm tra» & «Có thiếu sót không?»"
slug: "15-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Ngọc Hiển, Bùi Tuấn Anh (GV THPT Yên Thủy, Hòa Bình)"
issue: 345
month: "03"
year: 2006
magazine_pages: "31"
pages: "31"
lang: vi
permalink: /thtt/345/15-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/photos/banner-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Giải đáp: Chấm bài kiểm tra

*(Đề đăng trên THTT số 340, tháng 10.2005)*

- Do đặt sai điều kiện cho ẩn phụ $t$: $0 \le t \le 3\sqrt{2}$ nên lời giải của bạn học sinh đã đưa ra kết quả không đúng $\dfrac{6\sqrt{2} - 9}{2} \le m \le 5$ (!).
- Nhận thấy từ cách đặt $t = \sqrt{7 - x} + \sqrt{2 + x}$ ta có $\dfrac{t^2 - 9}{2} = \sqrt{(7 - x)(2 + x)} \ge 0$, đồng thời theo BĐT Bunhiacovski $\sqrt{7 - x} + \sqrt{2 + x} \le 3\sqrt{2}$, nên điều kiện đúng của $t$ phải là $3 \le t \le 3\sqrt{2}$ (cũng có thể dùng đạo hàm để tìm tập giá trị của $t$).
- *Điều chỉnh lại lời giải:* Với phép đặt ẩn phụ trên, phương trình trở thành:

$$-\frac{t^2}{2} + t + \frac{9}{2} = m.$$

Xét hàm $y = -\dfrac{t^2}{2} + t + \dfrac{9}{2}$ trên đoạn $[3; 3\sqrt{2}]$, lúc đó $y' = -t + 1 < 0,\ \forall t \in [3; 3\sqrt{2}]$. Ta có bảng biến thiên sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/345/figures/sai-lam-bang-bien-thien.svg' | relative_url }}" alt="Bảng biến thiên hàm số y = -t^2/2 + t + 9/2">
</figure>

Từ bảng biến thiên ta thấy phương trình đã cho có nghiệm khi $\dfrac{6\sqrt{2} - 9}{2} \le m \le 3$.

*Nhận xét:* Có nhiều bạn gửi bài phân tích rõ chỗ sai, hoặc giải lại bằng phương pháp đồ thị (đặt $u = \sqrt{7 - x}, v = \sqrt{2 + x}$). Các bạn có lời bình tốt hơn cả: Nguyễn Mạnh Hưng (Bắc Ninh), Nguyễn Bình (Thái Bình), Phạm Thị Như Quỳnh, Bạch Nguyễn Hoài Anh (Nghệ An), Lê Thị Vân (Thanh Hóa) — *Ngọc Hiển*.

## Có thiếu sót không?

Trong một cuốn sách luyện thi Đại học, Cao đẳng có bài toán với nội dung:

*Cho họ đường cong $y = f(x) = \dfrac{x^2 + mx - 6}{x - m}$ $(C_m)$. Tìm những điểm trên mặt phẳng tọa độ mà $(C_m)$ không đi qua với mọi $m$.*

**Lời giải như sau:**

Giả sử $M(x_0, y_0)$ là một điểm thỏa mãn điều kiện đề bài, thế thì:

$$y_0 \neq \frac{x_0^2 + mx_0 - 6}{x_0 - m}, \quad \forall m \iff y_0 x_0 - my_0 - x_0^2 - mx_0 + 6 \neq 0, \quad \forall m$$

$$\iff (-y_0 - x_0)m + (y_0 x_0 - x_0^2 + 6) = 0 \text{ vô nghiệm}$$

$$\iff \begin{cases} -y_0 - x_0 = 0 \\ y_0 x_0 - x_0^2 + 6 \neq 0 \end{cases} \iff \begin{cases} -y_0 = x_0 \\ x_0^2 \neq 3 \end{cases} \iff \begin{cases} y_0 = -x_0 \\ x_0 \neq \pm\sqrt{3}. \end{cases}$$

Vậy những điểm cần tìm nằm trên đường thẳng $y = -x$ với $x \neq \pm\sqrt{3}$.

*Theo bạn lời giải trên có thiếu sót gì không? Kết quả của bạn như thế nào?*

*Bùi Tuấn Anh (GV THPT Yên Thủy, Hòa Bình)*
