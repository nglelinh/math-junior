---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán (Bài toán 87 – Bài toán 89)"
slug: "nhieu-cach-giai-cho-mot-bai-toan-87-89"
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Văn Xá – Lê Mai – La Đại Cương"
issue: 567
month: 9
year: 2024
magazine_pages: "44–45"
pages: "44–45"
lang: vi
permalink: /thtt/567/nhieu-cach-giai-cho-mot-bai-toan-87-89/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/567/photos/sec-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## BÀI TOÁN 87

*Cho các số thực $x, y$ thỏa mãn $x^2 + y^2 - xy = 4$. Tìm giá trị nhỏ nhất và giá trị lớn nhất của biểu thức $P = x^2 + y^2$.*

### Lời giải

**Cách 1.** Nếu $y = 0 \Rightarrow x^2 = 4$ thì $P = 4$. Ta xét trường hợp $y \ne 0$. Lúc này:
$$\frac{P}{4} = \frac{x^2 + y^2}{x^2 + y^2 - xy} \Leftrightarrow \frac{P}{4} = \frac{\left(\dfrac{x}{y}\right)^2 + 1}{\left(\dfrac{x}{y}\right)^2 + 1 - \dfrac{x}{y}}.$$
Đặt $t = \dfrac{x}{y}$ ta được $\dfrac{P}{4} = \dfrac{t^2 + 1}{t^2 + 1 - t} \Leftrightarrow P(t^2 + 1 - t) = 4(t^2 + 1) \Leftrightarrow (P-4)t^2 - Pt + (P-4) = 0$ $(1)$.
- Nếu $P = 4$ thì phương trình $(1)$ có nghiệm $t = 0$.
- Nếu $P \ne 4$ thì phương trình $(1)$ là phương trình bậc hai ẩn $t$, có nghiệm khi:
  $$\Delta = P^2 - 4(P-4)^2 \ge 0 \Leftrightarrow 3P^2 - 32P + 64 \le 0 \Leftrightarrow \frac{8}{3} \le P \le 8.$$

*Kết luận:*
- $\min P = \dfrac{8}{3}$, đạt được khi $\begin{cases} x^2 + y^2 - xy = 4 \\ x^2 + y^2 = \dfrac{8}{3} \end{cases} \Leftrightarrow \begin{cases} xy = -\dfrac{4}{3} \\ (x+y)^2 = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= \frac{2}{\sqrt{3}},\; y = -\frac{2}{\sqrt{3}} \\ x &= -\frac{2}{\sqrt{3}},\; y = \frac{2}{\sqrt{3}}. \end{aligned}\right.$
- $\max P = 8$, đạt được khi $\begin{cases} x^2 + y^2 - xy = 4 \\ x^2 + y^2 = 8 \end{cases} \Leftrightarrow \begin{cases} xy = 4 \\ (x-y)^2 = 0 \end{cases} \Leftrightarrow \left[\begin{aligned} x &= y = 2 \\ x &= y = -2. \end{aligned}\right.$

---

**Cách 2.** Đặt $t = x + y$ thì từ $x^2 + y^2 - xy = 4$ ta có $xy = \dfrac{t^2 - 4}{3}$. Vì $(x+y)^2 \ge 4xy$ nên $t^2 \ge 4\cdot\dfrac{t^2 - 4}{3} \Leftrightarrow t^2 \le 16$.
Lúc này $P = x^2 + y^2 = (x+y)^2 - 2xy = t^2 - 2\cdot\dfrac{t^2 - 4}{3} = \dfrac{t^2 + 8}{3}$.
Do $0 \le t^2 \le 16$ nên $\dfrac{8}{3} \le P = \dfrac{t^2 + 8}{3} \le 8$. Tương tự như cách 1, ta cũng kết luận được $\min P = \dfrac{8}{3}$ và $\max P = 8$ tại các điểm dấu bằng tương ứng.

---

**Cách 3.**
- Ta chứng minh $x^2 + y^2 \le 8$: thật vậy, $x^2 + y^2 \le 8 \Leftrightarrow x^2 + y^2 \le 2(x^2 + y^2 - xy) \Leftrightarrow (x-y)^2 \ge 0$ (luôn đúng). Vậy $\max P = 8$ khi $x = y = 2$ hoặc $x = y = -2$.
- Ta chứng minh $x^2 + y^2 \ge \dfrac{8}{3}$: thật vậy, $x^2 + y^2 \ge \dfrac{8}{3} \Leftrightarrow x^2 + y^2 \ge \dfrac{2}{3}(x^2 + y^2 - xy) \Leftrightarrow (x+y)^2 \ge 0$ (luôn đúng). Vậy $\min P = \dfrac{8}{3}$ khi $x = \dfrac{2}{\sqrt{3}}, y = -\dfrac{2}{\sqrt{3}}$ hoặc $x = -\dfrac{2}{\sqrt{3}}, y = \dfrac{2}{\sqrt{3}}$.

---

**Cách 4.** Tìm điều kiện của $P$ để hệ phương trình $\begin{cases} x^2 + y^2 = P \\ x^2 + y^2 - xy = 4 \end{cases}$ $(\text{I})$ có nghiệm.
Đặt $u = x + y, v = xy$ thì hệ $(\text{I})$ trở thành $\begin{cases} u^2 - 2v = P \\ u^2 - 3v = 4 \end{cases} \Leftrightarrow \begin{cases} u^2 = 3P - 8 \\ v = P - 4 \end{cases}$ $(\text{II})$.
Hệ $(\text{I})$ có nghiệm $(x; y)$ khi và chỉ khi hệ $(\text{II})$ có nghiệm $(u; v)$ thỏa mãn $u^2 \ge 4v$, tức là:
$$\begin{cases} 3P - 8 \ge 4(P - 4) \\ 3P - 8 \ge 0 \end{cases} \Leftrightarrow \frac{8}{3} \le P \le 8.$$
Từ đó suy ra $\max P = 8$ và $\min P = \dfrac{8}{3}$.

---

**Cách 5.** Vì $x^2 + y^2 - xy = 4$ nên
$$P = x^2 + y^2 = xy + 4 \le \frac{x^2 + y^2}{2} + 4 = \frac{1}{2}P + 4 \Rightarrow P \le 8.$$
Mặt khác, ta có
$$P = 4 + xy \ge 4 - \frac{x^2 + y^2}{2} = 4 - \frac{1}{2}P \Rightarrow P \ge \frac{8}{3}.$$
Từ đó tìm được $\max P = 8$ và $\min P = \dfrac{8}{3}$ cùng các dấu bằng như trên.

*NGUYỄN VĂN XÁ (GV THPT Yên Phong số 2, Bắc Ninh)*

*Nhận xét.* Kỳ này các bạn Nguyễn Hùng Cường (Bình Định), Huỳnh Trịnh Vĩnh Phúc (TP. Hồ Chí Minh) cũng đóng góp một số cách giải tương tự. — *LÊ MAI (Hà Nội)*.

---

## BÀI TOÁN 89 *(Đề ra kỳ này)*

*Mời các bạn gửi lời giải BÀI TOÁN 89 về Tòa soạn Tạp chí TH&TT trước ngày 31/10/2024.*

**BÀI TOÁN 89.** Cho tam giác $ABC$ cân tại $A$ với $H$ là trung điểm cạnh $BC$. Hình chiếu vuông góc của $H$ trên cạnh $AC$ là $D$. Gọi $E$ là trung điểm của $HD$. Chứng minh rằng $AE$ vuông góc với $BD$.

*LA ĐẠI CƯƠNG (GV THPT Cam Lộ, Quảng Trị)*
