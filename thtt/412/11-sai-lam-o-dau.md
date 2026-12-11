---
layout: thtt_article
title: "Bài toán thật đơn giản! & Giải đáp bài «Một lời giải hay?»"
slug: "11-sai-lam-o-dau"
section: "Sai lầm ở đâu?"
author: "Thân Văn Dự (GV THPT Sơn Động Số 3, Bắc Giang), Ngọc Hiển"
issue: 412
month: "10"
year: 2011
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/412/11-sai-lam-o-dau/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/412/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Sai lầm ở đâu?">
</figure>

### Bài toán thật đơn giản!

Sau tiết học toán, thầy giáo cho bài tập về nhà:

*Cho họ mặt cầu $(S_\alpha)$ có phương trình $x^2 + y^2 + z^2 - 2x\sin\alpha - 2y\cos\alpha - 8 = 0$ ($\alpha \in \mathbb{R}$). Chứng minh tâm $I$ của họ mặt cầu $(S_\alpha)$ luôn nằm trên một đường cố định.*

**Lời giải của Nam:** Gọi $I(x_I; y_I)$ là tâm của một mặt cầu thuộc họ $(S_\alpha)$ thì $x_I = \sin\alpha$, $y_I = \cos\alpha$. Suy ra $x_I^2 + y_I^2 = \sin^2\alpha + \cos^2\alpha = 1$. Vậy tâm $I$ luôn nằm trên đường tròn có phương trình $x^2 + y^2 = 1$.

*Câu hỏi cho bạn đọc:* Lời giải của bạn Nam đã thật chính xác chưa? Nếu là bạn thì bạn sẽ giải bài toán này như thế nào?

*Thân Văn Dự (GV THPT Sơn Động Số 3, Bắc Giang)*

### Giải đáp bài: Một lời giải hay?

*(Đề đăng trên THTT số 410, tháng 8 năm 2011)*

- **Chỉ ra sai lầm:** Việc xét hàm số $f(t) = t^2 - t$ với $t \ge \dfrac{1}{2}$ trong lời giải là chưa chuẩn xác, vì $t = \sqrt{2x - 1}$ phụ thuộc $x$: điều kiện $t \ge \dfrac{1}{2} \Leftrightarrow x \ge \dfrac{5}{8}$. Như vậy lời giải đã bỏ sót khoảng $t \in \left[0; \dfrac{1}{2}\right)$, làm mất các nghiệm $x \in \left[\dfrac{1}{2}; \dfrac{5}{8}\right)$.
- **Lời giải đúng:** Với điều kiện $x \ge \dfrac{1}{2}$, phương trình $(1)$ tương đương với

$$\left(\sqrt{2x - 1} - \frac{1}{2}\right)^2 = \left(x - \frac{1}{2}\right)^2 \Leftrightarrow \left[\begin{array}{l} \sqrt{2x - 1} = x \\ \sqrt{2x - 1} = 1 - x \end{array}\right. \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 2 - \sqrt{2}. \end{array}\right.$$

Vậy phương trình $(1)$ có hai nghiệm là $x = 1$ và $x = 2 - \sqrt{2}$. $\blacksquare$

*Biểu dương các bạn có đáp án tốt:* Nguyễn Đức Nam (Hà Nam), Nguyễn Văn Linh (Ninh Bình), Hoàng Văn Hiệp (Thanh Hóa), Phan Nguyễn Thanh Sơn, Lê Đức Cương, Trần Trung Hiếu (Nghệ An), Trương Xuân An (Hà Tĩnh), Trần Thị Mỹ Ánh (Phú Yên). — *Ngọc Hiển*
