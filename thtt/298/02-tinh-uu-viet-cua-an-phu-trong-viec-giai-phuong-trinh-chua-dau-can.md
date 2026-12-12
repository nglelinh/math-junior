---
layout: thtt_article
title: "Tính ưu việt của ẩn phụ trong việc giải phương trình chứa dấu căn"
slug: "02-tinh-uu-viet-cua-an-phu-trong-viec-giai-phuong-trinh-chua-dau-can"
section: "Dành cho Trung học cơ sở"
author: "Ngô Đức Minh (GV THCS Ngô Gia Tự, Hải Phòng)"
issue: 298
month: "04"
year: 2002
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/298/02-tinh-uu-viet-cua-an-phu-trong-viec-giai-phuong-trinh-chua-dau-can/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/298/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Việc giải phương trình (PT) chứa dấu căn thường gây ra nhiều khó khăn, phức tạp: nếu nâng lên lũy thừa để làm mất dấu căn thì dẫn đến phương trình bậc cao và không biết cách giải. Tuy nhiên nếu biết cách đặt ẩn phụ một cách thích hợp thì có thể chuyển phương trình chứa dấu căn về hệ phương trình hai ẩn nên sử dụng được cách giải quen thuộc. Bài viết này đưa ra nhiều ví dụ minh họa với các tình huống từ đơn giản đến phức tạp nhằm hình thành kĩ năng đặt ẩn phụ khi gặp phương trình chứa dấu căn.

**Bài toán 1.** *Giải phương trình*
$$x^2 - \sqrt{x + 5} = 5. \qquad (1)$$

**Giải.** Điều kiện: $x + 5 \ge 0 \iff x \ge -5$.
Đặt ẩn phụ $\sqrt{x + 5} = y$ với $y \ge 0$. Từ đó PT $(1)$ chuyển thành hệ phương trình:
$$\begin{cases} x^2 - y = 5 & (2) \\ y^2 - x = 5. & (3) \end{cases}$$
Trừ theo từng vế $(2)$ và $(3)$ được $x^2 - y^2 + x - y = 0 \iff (x - y)(x + y + 1) = 0$. Xảy ra $2$ trường hợp:
a) $x - y = 0$ hay $x = y \ge 0$, thay vào $(2)$ có $x^2 - x - 5 = 0$, giải ra được $x_1 = \dfrac{1}{2}(1 + \sqrt{21})$.
b) $x + y + 1 = 0$ hay $y = -x - 1 \ge 0$, thay vào $(2)$ có $x^2 + x - 4 = 0$, giải ra được $x_2 = -\dfrac{1}{2}(1 + \sqrt{17})$.

Vì $2$ nghiệm $x_1, x_2$ thỏa mãn điều kiện đề bài nên PT $(1)$ có $2$ nghiệm $x_1, x_2$ như trên.

**Bài toán 2.** *Giải phương trình*
$$\sqrt{1 + \sqrt{1 - x^2}} = x\left(1 + 2\sqrt{1 - x^2}\right). \qquad (4)$$

**Giải.** Điều kiện: $-1 \le x \le 1$.
Đặt ẩn phụ $\sqrt{1 - x^2} = y$ với $y \ge 0$. Từ đó PT $(4)$ chuyển thành hệ phương trình:
$$\begin{cases} \sqrt{1 + y} = x(1 + 2y) & (5) \\ x^2 = 1 - y^2. & (6) \end{cases}$$
Từ $(5)$ có $x \ge 0$ nên $1 + y = x^2(1 + 2y)^2$. Kết hợp với $(6)$ được:
$$4y^4 + 4y^3 - 3y^2 - 3y = 0 \implies y(y + 1)(4y^2 - 3) = 0.$$
Vì $y \ge 0$ nên PT trên chỉ có nghiệm: $y_1 = 0$, $y_2 = \dfrac{\sqrt{3}}{2}$.
Thay vào $(6)$ với điều kiện $0 \le x \le 1$ được $x_1 = 1$, $x_2 = \dfrac{1}{2}$. Đây là $2$ nghiệm của PT $(4)$.

Có một số trường hợp ta phải đặt $2$ ẩn phụ.

**Bài toán 3.** *Giải phương trình*
$$\sqrt[3]{x} + \sqrt[3]{35 - x} = 5. \qquad (7)$$

**Giải.** Đặt $\sqrt[3]{x} = a$ và $\sqrt[3]{35 - x} = b$. Từ đó PT $(7)$ chuyển thành hệ phương trình:
$$\begin{cases} a + b = 5 & (8) \\ a^3 + b^3 = 35. & (9) \end{cases}$$
Biến đổi $(9)$ thành $(a + b)^3 - 3ab(a + b) = 35$. Kết hợp với $(8)$ được $ab = 6$ $(10)$.
Giải hệ PT $(8), (10)$ được hai nghiệm $a_1 = 3, b_1 = 2$ và $a_2 = 2, b_2 = 3$. Từ đó có $x_1 = 27$ và $x_2 = 8$ là $2$ nghiệm của PT $(7)$.

**Bài toán 4.** *Giải phương trình*
$$\sqrt[3]{x - 2} + \sqrt{x + 1} = 3. \qquad (11)$$

**Giải.** Điều kiện $x \ge -1$.
Đặt ẩn phụ $\sqrt[3]{x - 2} = a$ và $\sqrt{x + 1} = b$ với $b \ge 0$ thì PT $(11)$ chuyển thành hệ phương trình:
$$\begin{cases} a + b = 3 & (12) \\ a^3 - b^2 = -3. & (13) \end{cases}$$
Từ $(12)$ có $b = 3 - a$, thay thế vào $(13)$ được $a^3 - a^2 + 6a - 6 = 0 \implies (a - 1)(a^2 + 6) = 0 \implies a - 1 = 0 \implies a = 1$, thỏa mãn $b = 3 - a \ge 0$.
Từ đó có $x = 2 + a^3 = 3$ thỏa mãn điều kiện đề bài.

**Bài toán 5.** *Giải phương trình*
$$\sqrt{2 - \sqrt{2}(1 + x)} + \sqrt[4]{2x} = 1. \qquad (14)$$

**Giải.** Điều kiện: $0 \le x \le \sqrt{2} - 1$.
Đặt ẩn phụ: $\sqrt{2 - \sqrt{2}(1 + x)} = \sqrt[4]{2}\,a$ với $a \ge 0$; $\sqrt[4]{2x} = \sqrt[4]{2}\,b$ với $b \ge 0$ và $x = b^4$. Từ đó PT $(14)$ chuyển thành hệ phương trình:
$$\begin{cases} \sqrt[4]{2}(a + b) = 1 & (15) \\ a^2 + b^4 = \sqrt{2} - 1. & (16) \end{cases}$$
Dùng phương pháp thế, từ $(15)$ và $(16)$ có PT:
$$\frac{1}{\sqrt{2}} - \frac{2b}{\sqrt[4]{2}} + b^2 + b^4 - \sqrt{2} + 1 = 0$$
$$\implies (b^2 + 1)^2 - \left(b + \frac{1}{\sqrt[4]{2}}\right)^2 = 0 \implies b^2 - b + 1 - \frac{1}{\sqrt[4]{2}} = 0 \quad (\text{do } b \ge 0).$$
Giải PT này được
$$\Delta = \frac{4 - 3\sqrt[4]{2}}{\sqrt[4]{2}} \implies 2b = 1 \pm \sqrt{\frac{4 - 3\sqrt[4]{2}}{\sqrt[4]{2}}}$$
(thỏa mãn $b \ge 0$ vì $0 < 4 - 3\sqrt[4]{2} < \sqrt[4]{2}$). Từ đó tính được $x = b^4 \ge 0$.

Xét điều kiện $x \le \sqrt{2} - 1 \iff b^4 \le \sqrt{2} - 1$. Thử thấy $(1 + \sqrt{\Delta})^4 \le 16(\sqrt{2} - 1)$. Suy ra PT $(14)$ có $2$ nghiệm là
$$x = \frac{1}{16}\left(1 \pm \sqrt{\frac{4 - 3\sqrt[4]{2}}{\sqrt[4]{2}}}\right)^4.$$

Các ví dụ trên cho thấy tính ưu việt của việc đặt ẩn phụ khi giải phương trình chứa dấu căn. Việc đặt ẩn phụ như thế nào phụ thuộc vào dạng cụ thể của phương trình. Các bạn hãy thử sức bằng cách giải các phương trình dưới đây và tìm tòi, sáng tạo các bài toán mới.

## Bài tập

**Bài 1.** Giải các phương trình sau:
a) $\sqrt[3]{x - 1} + \sqrt[3]{x - 2} = \sqrt[3]{2x - 3}$
b) $\sqrt{x} + \sqrt{x - \sqrt{1 - x}} = 1$
c) $\sqrt{x + \sqrt{x}} - \sqrt{x - \sqrt{x}} = \dfrac{3}{2}\sqrt{\dfrac{x}{x + \sqrt{x}}}$.

**Bài 2.** Giải và biện luận phương trình $\sqrt{a + x} + \sqrt{a - x} = a$.
