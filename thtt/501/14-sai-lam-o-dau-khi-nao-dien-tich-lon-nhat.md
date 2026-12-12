---
layout: thtt_article
title: "Sai lầm ở đâu?: Khi nào diện tích lớn nhất?"
slug: 14-sai-lam-o-dau-khi-nao-dien-tich-lon-nhat
section: "Sai lầm ở đâu?"
author: "KIHIVI & Nguyễn Văn Xá"
issue: 501
month: "03"
year: 2019
magazine_pages: "47"
pages: [49]
lang: vi
permalink: /thtt/501/14-sai-lam-o-dau-khi-nao-dien-tich-lon-nhat/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/501/photos/header-sai-lam-o-dau.webp' | relative_url }}" alt="Mục Sai lầm ở đâu?">
</figure>

### Giải đáp: Được điểm 10! *(Đề đăng trên TH&TT số 497, tháng 11 năm 2018)*

**Phân tích.** Bạn Mỹ Linh phạm hai sai lầm: thứ nhất, khi đặt $t = \dfrac{x}{y}$, điều kiện đúng của $t$ phải là $t < -\sqrt{3}$ hoặc $t > \sqrt{3}$ (không phải $t \in \mathbb{R}$); thứ hai, chưa kiểm tra có tồn tại $x, y$ để $P = -6, P = 3$ hay không mà đã kết luận.

**Lời giải đúng.** Với $x^2 - 3y^2 = 1$, ta có:

$$P = \frac{3y^2 + 12xy + x^2 + 1}{2xy + 2x^2 - 1} = \frac{2x^2 + 12xy}{x^2 + 2xy + 3y^2}.$$

- Với $y = 0$: $P = 2$.
- Với $y \ne 0$: đặt $t = \dfrac{x}{y}$. Do $x^2 = 3y^2 + 1 > 3y^2 \Rightarrow t^2 > 3 \Leftrightarrow t < -\sqrt{3}$ hoặc $t > \sqrt{3}$. Khi đó $P = f(t) = \dfrac{2t^2 + 12t}{t^2 + 2t + 3}$ trên $\mathbb{R} \setminus [-\sqrt{3}; \sqrt{3}]$.

Ta có $f'(t) = \dfrac{-8t^2 + 12t + 36}{(t^2 + 2t + 3)^2} = 0 \Leftrightarrow t = -\dfrac{3}{2}$ (loại) hoặc $t = 3$ (nhận).

Khảo sát trên $(-\infty; -\sqrt{3}) \cup (\sqrt{3}; +\infty)$:
- Trên $(-\infty; -\sqrt{3})$: $f'(t) < 0$, $f(t)$ giảm từ $2$ xuống $\dfrac{-3 - 5\sqrt{3}}{2}$ (nhầm in trong bảng: thực chất $\lim_{t \to -\sqrt{3}^-} f(t) = \dfrac{6 - 12\sqrt{3}}{6 - 2\sqrt{3}} = -\dfrac{3 + 5\sqrt{3}}{2}$).
- Trên $(\sqrt{3}; +\infty)$: $f'(t) > 0$ trên $(\sqrt{3}; 3)$ và $f'(t) < 0$ trên $(3; +\infty)$, đạt cực đại $f(3) = 3$ và tiến về $2$ khi $t \to +\infty$.

Vậy $-\dfrac{3 + 5\sqrt{3}}{2} < f(t) \le 3$ với mọi $t \in \mathbb{R} \setminus [-\sqrt{3}; \sqrt{3}]$. Do đó $\max P = 3$ khi $x = \pm\dfrac{3}{\sqrt{6}}, y = \pm\dfrac{1}{\sqrt{6}}$ và $P$ không có giá trị nhỏ nhất. **Chọn đáp án C.**

*Nhận xét (KIHIVI):* Tuyên dương các bạn phát hiện đúng sai lầm từ Hưng Yên, Thừa Thiên Huế, Bình Định.

---

### Đề kỳ này: Khi nào diện tích lớn nhất?

Trong giờ học Toán, Thầy giáo cho bài toán:

*Trong mặt phẳng tọa độ $Oxy$ cho các điểm $I(1; 3), M(2; 5), A(2; 2)$. Gọi $(C)$ là đường tròn tâm $I$ bán kính $IM$. Viết phương trình đường thẳng $\Delta$ đi qua $A$ và cắt $(C)$ tại $P, Q$ sao cho $\triangle IPQ$ có diện tích lớn nhất.*

Bạn Phong giải như sau:
- Ta có $R = IM = \sqrt{5} > IA = \sqrt{2}$. Diện tích $S_{\triangle IPQ} = \dfrac{1}{2}R^2\sin\widehat{PIQ} = \dfrac{5}{2}\sin\widehat{PIQ} \le \dfrac{5}{2}$.
- Dấu bằng xảy ra khi $IP \perp IQ$, khi đó $d(I, \Delta) = R\sin 45^\circ = \sqrt{\dfrac{5}{2}}$.
- Gọi phương trình $\Delta: a(x - 2) + b(y - 2) = 0$ ($a^2 + b^2 \ne 0$). Ta có:

$$d(I, \Delta) = \frac{\lvert -a + b \rvert}{\sqrt{a^2 + b^2}} = \sqrt{\frac{5}{2}} \Leftrightarrow 3a^2 + 4ab + 3b^2 = 0 \Leftrightarrow a^2 + b^2 + 2(a + b)^2 = 0$$

Phương trình vô nghiệm, nên không có đường thẳng $\Delta$ nào thỏa mãn bài toán.

**Theo bạn, bạn Phong làm có đúng không? Nếu không, lời giải đúng là gì?**

*Nguyễn Văn Xá (GV THPT Yên Phong số 2, Bắc Ninh)*
