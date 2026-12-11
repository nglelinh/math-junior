---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/197 – Bài T10/197 và L1/197 – L2/197)"
slug: "03-giai-bai-ky-truoc-197"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 201
month: "3"
year: 1994
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/201/03-giai-bai-ky-truoc-197/
---

<figure class="thtt-fig thtt-banner">
  <img src="{{ '/public/thtt/201/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Mục Giải bài kì trước">
</figure>

## Bài T1/197

**Đề bài:** Chứng minh rằng: Nếu ba số $a$, $a + k$ và $a + 2k$ đều là các số nguyên tố lớn hơn $3$, thì $k$ chia hết cho $6$.

**Lời giải** *(của Phạm Hải Hòa, 7 toán, Năng khiếu, Hải Hưng)*:

Do $a$, $a + k$, $a + 2k$ đều là nguyên tố lớn hơn $3$ nên đều là số lẻ và không chia hết cho $3$.

- Vì $a$ và $a + k$ cùng lẻ nên:
  $$a + k - a = k \ \vdots \ 2 \qquad (1)$$
- Vì $a$, $a + k$, $a + 2k$ đều không chia hết cho $3$ nên khi chia cho $3$ ít nhất hai số có cùng số dư:
  - Nếu $a$ và $a + k$ có cùng số dư, thì suy ra $(a + k) - a = k \ \vdots \ 3$.
  - Nếu $a + k$ và $a + 2k$ có cùng số dư, thì suy ra $(a + 2k) - (a + k) = k \ \vdots \ 3$.
  - Nếu $a$ và $a + 2k$ có cùng số dư, thì suy ra $(a + 2k) - a = 2k \ \vdots \ 3$, nhưng $(2, 3) = 1$ nên $k \ \vdots \ 3$.

Vậy $k \ \vdots \ 3 \ (2)$. Từ $(1)$, $(2)$ và do $(2, 3) = 1$ ta suy ra $k \ \vdots \ 6$ (đpcm).

**Nhận xét** *(Tố Nguyên)*:
1. Có rất nhiều bạn có lời giải tốt và bằng nhiều cách khác nhau.
2. Có một vài bạn tổng quát hóa không đúng cho bài toán gồm $n$ số nguyên tố lập thành một cấp số cộng.

---

## Bài T2/197

**Đề bài:** Cho $a, b, c$ là 3 số dương thỏa mãn $a^2 + b^2 + c^2 = 4\sqrt{abc}$ *(bản in đề ghi $\ge 4\sqrt{abc}$, các lời giải dùng đẳng thức $= 4\sqrt{abc}$ như đề gốc)*. Chứng minh rằng:
$$a + b + c \ge 2\sqrt{abc}$$

**Lời giải:**

*Cách 1 (Trần Anh Sơn, 7M Marie-Curie Hà Nội):*

Áp dụng bất đẳng thức Cô-si cho 3 số $a^2, b^2, c^2$ ta có:
$$a^2 + b^2 + c^2 \ge 3\sqrt[3]{a^2b^2c^2} \Rightarrow 4\sqrt{abc} \ge 3\sqrt[3]{a^2b^2c^2} \qquad (1)$$

Áp dụng bất đẳng thức Cô-si cho 3 số $a, b, c$ ta có:
$$a + b + c \ge 3\sqrt[3]{abc} \qquad (2)$$

Từ $(1)$, $(2)$ suy ra:
$$4\sqrt{abc}(a + b + c) \ge 9abc > 8abc \Rightarrow a + b + c > 2\sqrt{abc}.$$

*Cách 2 (Trần Thị Ngọc Hải, 8T Trường Chuyên Lê Khiết – Quảng Ngãi):*

Ta có:
$$a^2 + b^2 + c^2 \ge 2c\sqrt{a^2 + b^2} \ge 2c\sqrt{2ab} \Rightarrow 4\sqrt{abc} \ge 2c\sqrt{2ab} \Rightarrow 2 \ge c.$$
Tương tự $2 \ge b$; $2 \ge a$. Nhận xét $a, b, c$ không đồng thời bằng $2$ vì trái với giả thiết $a^2 + b^2 + c^2 = 4\sqrt{abc}$. Do đó:
$$a(a - 2) + b(b - 2) + c(c - 2) < 0 \Rightarrow a^2 + b^2 + c^2 < 2(a + b + c)$$
$$\Rightarrow 4\sqrt{abc} < 2(a + b + c) \Rightarrow 2\sqrt{abc} < a + b + c.$$

*Cách 3 (Vũ Văn Hoan, 9T – Phan Bội Châu – Nghệ An):*

Áp dụng bất đẳng thức Cô-si cho 6 số dương $a^2, b^2, c^2, a, b, c$ ta có:
$$a^2 + b^2 + c^2 + a + b + c \ge 6\sqrt[6]{a^3b^3c^3} = 6\sqrt{abc}$$
Mà $a^2 + b^2 + c^2 = 4\sqrt{abc} \Rightarrow a + b + c \ge 2\sqrt{abc}$. Đẳng thức xảy ra $\Leftrightarrow a^2 = b^2 = c^2 = a = b = c$. Vì $a, b, c > 0$ nên điều trên xảy ra khi và chỉ khi $a = b = c = 1$, trái với giả thiết $a^2 + b^2 + c^2 = 4\sqrt{abc}$. Do đó $a + b + c > 2\sqrt{abc}$.

**Nhận xét** *(Lê Thống Nhất)*: Có 60% lời giải gửi về đánh giá đúng rằng bất đẳng thức không thể trở thành đẳng thức, sử dụng bất đẳng thức Cô-si theo nhiều hướng phong phú (nhiều bạn từ Việt Trì, Hà Nội, Hà Tĩnh, Thanh Hóa, Ninh Bình, Nam Hà, Hải Phòng, Hải Hưng, Huế có lời giải tốt). Đặc biệt có 2 bạn *Lê Văn An* (9CT, Phan Bội Châu, Nghệ An) và *Phạm Anh Tuấn* (9NK Thuận Thành, Hà Bắc) đã tổng quát đúng bài toán theo 2 hướng khác nhau:

1. Cho $n$ số dương $a_1, a_2, \dots, a_n$ và $a_1^m + a_2^m + \dots + a_n^m = p\sqrt{a_1a_2\dots a_n}$ với $1 \le m < n$; $1 \le p < 2n$ thì:
   $$a_1^{n-m} + a_2^{n-m} + \dots + a_n^{n-m} \ge (2n - p)\sqrt{a_1a_2\dots a_n}.$$
2. Cho $n$ số dương $a_1, a_2, \dots, a_n$ thỏa mãn $\displaystyle\sum_{i=1}^n a_i^{n-1} = k\sqrt{\prod_{i=1}^n a_i}$ thì $\displaystyle\sum_{i=1}^n a_i \ge \frac{n^2}{k}\sqrt[n]{\prod_{i=1}^n a_i}$.

---

## Bài T3/197

**Đề bài:** Cho đường tròn tâm $O$, đường kính $AB$. Gọi $C, D$ là hai điểm theo thứ tự chia trong, chia ngoài đoạn $AB$ theo tỉ số $k > 1$. Gọi chu vi hai tam giác chung đáy $CD$, lần lượt có đỉnh $M$ ở trên đường tròn $(O)$, $N$ ở trên dây cung $AM$, là $P_1$ và $P_2$. Chứng minh rằng $P_1 < P_2 < 2AD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-01-t3-197.svg' | relative_url }}" alt="Hình vẽ Bài T3/197">
  <figcaption>Hình vẽ Bài T3/197</figcaption>
</figure>

**Lời giải:**

Lấy điểm $D'$ thuộc tia $BD$ sao cho $\widehat{CMB} = \widehat{BMD'}$. Khi đó $MB, MA$ lần lượt là phân giác trong và phân giác ngoài của góc $CMD'$. Ta có:
$$\frac{BD'}{BC} = \frac{AD'}{AC} = \frac{MD'}{MC}$$
Từ đó $\dfrac{CA}{BC} = \dfrac{AD'}{BD'}$. Suy tiếp ra $\dfrac{D'A}{D'B} = \dfrac{DA}{DB}$ (vì $\dfrac{CA}{CB} = \dfrac{DA}{DB}$). Suy ra $\dfrac{D'A}{AB} = \dfrac{DA}{AB}$. Vậy $D' \equiv D$.

Tức là $MB, MA$ lần lượt là phân giác trong và phân giác ngoài của $\widehat{CMD}$.

Lấy $E$ đối xứng với $C$ qua $AM$. Dễ thấy $E$ thuộc tia đối của tia $MD$. Trong $\triangle END$ có $EN + ND > ED$. Mà $NE = NC$, $ME = MC$ nên:
$$NC + ND > MC + MD \Rightarrow NC + ND + CD > MC + MD + CD$$
Hay $P_2 > P_1 \ (*)$.

Mặt khác từ $\widehat{AMB} = 90^\circ$ suy ra $\widehat{AND} > 90^\circ$. Do đó:
$$AD > ND \qquad (1)$$

Vì $N$ nằm trên dây $AM$ nên $ON < OA$. Do vậy:
$$NC < NO + OC < AO + OC = AC \qquad (2)$$

Từ $(1)$ và $(2)$ ta có:
$$P_2 = ND + NC + CD < AD + AC + CD = 2AD$$
Tức $P_2 < 2AD \ (**)$. Từ $(*)$ và $(**)$ ta được $P_1 < P_2 < 2AD$ (đpcm).

**Nhận xét** *(Vũ Kim Thủy)*: Bài giải trên dựa vào lời giải của *Nguyễn Anh Tú* (9H Trưng Vương) và *Nguyễn Quang Nghĩa* (9A Trưng Nhị, Hà Nội); nhiều bạn khác ở Việt Trì, Hải Phòng, Hà Nội, Hải Hưng, Thanh Hóa, Nghệ An, Huế, Quảng Ngãi và Bà Rịa – Vũng Tàu cũng có bài giải tốt.

---

## Bài T4/197

**Đề bài:** Với mỗi cặp số nguyên dương nguyên tố cùng nhau $(p, q)$ đặt:
$$S = \left[\frac{q}{p}\right] + \left[\frac{2q}{p}\right] + \dots + \left[\frac{(p - 1)q}{p}\right]$$
trong đó $[x]$ là số nguyên lớn nhất không vượt quá $x$. Xác định các giá trị $p, q$ để $S$ là một số nguyên tố.

**Lời giải** *(của nhiều bạn)*:

Với mỗi $a \in \mathbb{R}$ đặt $\{a\} = a - [a]$. Khi đó, với $k \in \mathbb{N}$ có $\left\{\dfrac{kq}{p}\right\} = \dfrac{r_k}{p}$, ở đây $r_k$ là số dư trong phép chia $kq$ cho $p$. Do vậy:
$$S = \frac{q}{p} + \frac{2q}{p} + \dots + \frac{(p - 1)q}{p} - \left(\frac{r_1}{p} + \frac{r_2}{p} + \dots + \frac{r_{p-1}}{p}\right) = \frac{(p - 1)q}{2} - \left(\frac{r_1}{p} + \frac{r_2}{p} + \dots + \frac{r_{p-1}}{p}\right)$$

Vì $(q, p) = 1$ nên $r_k \ne 0\ \forall k = 1, 2, \dots, p - 1$. Hơn nữa, ta sẽ chứng minh $r_1, r_2, \dots, r_{p-1}$ đôi một khác nhau. Thật vậy, giả sử ngược lại $\exists i, j \in \{1, 2, \dots, p - 1\}$, $i < j$ mà $r_i = r_j$. Khi đó $1 \le j - i \le p - 2 \ (1)$ và $(j - i)q \ \vdots \ p \ (2)$. Từ $(2) \Rightarrow (j - i) \ \vdots \ p$ (do $(q, p) = 1$), mâu thuẫn với $(1)$. Do đó:
$$\frac{r_1}{p} + \frac{r_2}{p} + \dots + \frac{r_{p-1}}{p} = \frac{1}{p} + \frac{2}{p} + \dots + \frac{p - 1}{p} = \frac{p - 1}{2}$$
Suy ra:
$$S = \frac{(p - 1)(q - 1)}{2} \qquad (3)$$

Từ $(3)$ ta thấy để $S$ là nguyên tố cần có $p, q \ne 1 \ (*)$ và ít nhất một trong hai số $p, q$ là số lẻ. Xét:

- **Trường hợp 1:** $p, q$ cùng là số lẻ. Khi đó $p, q \ge 3$ (do $(*)$) và $p \ne q$ (do $(p, q) = 1$). Kết hợp với $(3)$ suy ra $S$ là số chẵn lớn hơn $2$, và do đó $S$ không phải là số nguyên tố.
- **Trường hợp 2:** $p$ là số chẵn và $q$ là số lẻ. Khi đó $S$ là số nguyên tố khi và chỉ khi:
  $$\left[\begin{aligned} &\begin{cases} (p, q) = 1 \\ p - 1 = 1 \\ \dfrac{q - 1}{2} \in \mathcal{P} \end{cases} \\ &\begin{cases} (p, q) = 1 \\ (p - 1) \in \mathcal{P} \\ \dfrac{q - 1}{2} = 1 \end{cases} \end{aligned}\right. \Longleftrightarrow \left[\begin{aligned} &\begin{cases} p = 2 \\ q = 2l + 1,\text{ với } l \in \mathcal{P} \end{cases} \\ &\begin{cases} p = t + 1,\text{ với } t \in \mathcal{P} \text{ và } t \not\equiv 2 \pmod{3} \\ q = 3 \end{cases} \end{aligned}\right. \qquad (4)$$
  trong đó $\mathcal{P}$ là tập số nguyên tố.
- **Trường hợp 3:** $p$ là số lẻ và $q$ là số chẵn. Do tính đối xứng đối với $p, q$ của biểu thức $(3)$ nên từ trường hợp 2 ta được $S$ là số nguyên tố khi và chỉ khi:
  $$\left[\begin{aligned} &\begin{cases} p = 2m + 1,\text{ với } m \in \mathcal{P} \\ q = 2 \end{cases} \\ &\begin{cases} p = 3 \\ q = n + 1,\text{ với } n \in \mathcal{P} \text{ và } n \not\equiv 2 \pmod{3} \end{cases} \end{aligned}\right. \qquad (5)$$

Vậy tất cả các cặp giá trị $p, q$ cần tìm được xác định theo $(4)$ và $(5)$.

**Nhận xét** *(Nguyễn Khắc Minh)*: Trong 112 lời giải gửi về có 11 lời giải sai; nhiều bạn thừa nghiệm (quên điều kiện $(p, q) = 1$) hoặc bỏ sót $(p, q) = (3, 4)$ và $(4, 3)$ do nhầm tưởng mọi số nguyên tố $t$ đều thỏa $t \equiv 1$ hoặc $2 \pmod 3$ (quên $t = 3$). Tòa soạn tuyên dương nhiều bạn giải tốt từ Hà Nội, Thanh Hóa, Vĩnh Phú, Hà Bắc, Hải Phòng, Thái Bình, Ninh Bình, Vinh, Quảng Ngãi, Huế, Nha Trang và Quy Nhơn.

---

## Bài T5/197

**Đề bài:** Cho số tự nhiên $c \ge 3$. Xây dựng dãy số tự nhiên $\{a_n\}$ như sau:
$$a_1 = c, \qquad a_n = a_{n-1} - \left[\frac{a_{n-1}}{2}\right] + 1;\quad n = 2, 3, \dots$$
($[x]$ kí hiệu số nguyên lớn nhất không vượt quá $x$). Chứng minh $\displaystyle\lim_{n \to \infty} a_n = 3$.

**Lời giải:**

- Trước hết, ta chứng minh $a_n \ge 3 \ (1)$ với $\forall n \ge 1$. Thật vậy, với $n = 1$ có $a_1 \ge 3$ (theo giả thiết). Giả sử đã có $(1)$ với $n = k$ ($k \ge 1$). Khi đó:
  $$a_{k+1} = a_k - \left[\frac{a_k}{2}\right] + 1 \ge \frac{a_k}{2} + 1 \ge \frac{5}{2}$$
  và do $a_{k+1} \in \mathbb{N}$ nên $a_{k+1} \ge 3$. Theo nguyên lí quy nạp, ta có $(1)\ \forall n \ge 1$.
- Tiếp theo, ta chứng minh: nếu $a_n > 3$ thì $a_{n+1} < a_n \ (2)$. Thật vậy, từ $a_n > 3 \Rightarrow a_n \ge 4$ (do $a_n \in \mathbb{N}$) $\Rightarrow \dfrac{a_n}{2} \ge 2 \Rightarrow \left[\dfrac{a_n}{2}\right] \ge 2 \Rightarrow a_{n+1} = a_n - \left[\dfrac{a_n}{2}\right] + 1 \le a_n - 1 < a_n$.
- Từ $(1)$ và $(2)$ suy ra $\exists i \in \mathbb{N}^*$ sao cho $a_i = 3$ (vì nếu ngược lại $a_n > 3\ \forall n \in \mathbb{N}^*$ thì đoạn $[3, c]$ sẽ chứa vô số số nguyên đôi một khác nhau!). Theo cách xác định dãy $\{a_n\}$ dễ có $a_n = 3\ \forall n \ge i$. Bởi vậy $\displaystyle\lim_{n \to \infty} a_n = 3$ (đpcm).

**Nhận xét** *(Nguyễn Khắc Minh)*:
1. Một số bạn mắc sai lầm cơ bản như mới chỉ chứng minh $(1)$ đã vội kết luận $\lim a_n = 3$, hoặc dùng $\lim [a_n/2] = [\lim a_n / 2]$ mà không chứng minh. Nhiều bạn trên cả nước gửi lời giải tốt.
2. Bạn *Nguyễn Thái Hà* (Marie-Curie, Hà Nội) đã chứng minh đúng (tuy không chặt chẽ) khẳng định mở rộng: Với $c \in \mathbb{R}$ cho trước, lập dãy $\{a_n\}$ xác định bởi $a_1 = c$, $a_n = a_{n-1} - \left[\dfrac{a_{n-1}}{2}\right] + 1$ ($n \ge 2$). Khi đó $\exists \lim_{n \to \infty} a_n$ và:
   $$\lim_{n \to \infty} a_n = \begin{cases} 3 + \{c\} & \text{nếu } c \ge 3 \\ 2 + \{c\} & \text{nếu } c < 3 \end{cases}$$
   ($\{c\} = c - [c]$ là phần lẻ của $c$).

---

## Bài T6/197

**Đề bài:** Giải phương trình:
$$25\left(3^{x^4 - 8x^2 + 14} + 25^{\frac{1}{2}x^4 - 4x^2 + 8}\right) = 29 - 18 \cdot 3^{x^4 - 8x^2 + 12} - 7^{x^4 - 8x^2 + 16}$$
*(Nguyên bản in nhầm dấu $+$ ở số mũ đầu tiên thành dấu $-$.)*

**Lời giải:**

Có 36 bạn đề nghị sửa lại đề ra và giải đúng theo đề đã sửa:
$$25\left(3^{x^4 - 8x^2 + 14} + 25^{\frac{1}{2}x^4 - 4x^2 + 8}\right) = 29 - 18 \times 3^{x^4 - 8x^2 + 12} - 7^{x^4 - 8x^2 + 16}$$

Dễ dàng đưa phương trình về dạng:
$$3^{t+1} + 5^{t+2} + 7^t = 29 \qquad \text{với } t = (x^2 - 4)^2 \ge 0$$

Gọi vế trái là $f(t)$ thì $f(t)$ là hàm đồng biến. Vì $t \ge 0$ nên $f(t) \ge f(0) = 29$. Đẳng thức xảy ra khi và chỉ khi $t = 0 \Leftrightarrow x = \pm 2$.

**Nhận xét** *(Lê Thống Nhất)*: Do sơ xuất nên đề in nhầm một dấu $+$ thành dấu $-$; đa số các bạn đều đoán ra nguyên bản và đính chính giúp. Với đề đã in, bạn *Nguyễn Thanh Hải* chứng minh phương trình có 4 nghiệm.

---

## Bài T7/197

**Đề bài:** Chứng minh rằng:
$$\sqrt[3]{\cos\frac{2\pi}{7}} + \sqrt[3]{\cos\frac{4\pi}{7}} + \sqrt[3]{\cos\frac{8\pi}{7}} = \sqrt[3]{\frac{5 - 3\sqrt[3]{7}}{2}}$$

**Lời giải:**

Đặt:
$$\alpha = 2\cos\frac{2\pi}{7};\quad \beta = 2\cos\frac{4\pi}{7};\quad \gamma = 2\cos\frac{8\pi}{7}$$
$$A = \sqrt[3]{\alpha} + \sqrt[3]{\beta} + \sqrt[3]{\gamma};\qquad B = \sqrt[3]{\alpha\beta} + \sqrt[3]{\beta\gamma} + \sqrt[3]{\gamma\alpha}$$

Xét phương trình $\cos 4x = \cos 3x \Leftrightarrow (\cos x - 1)(8\cos^3 x + 4\cos^2 x - 4\cos x - 1) = 0$ thì $\alpha, \beta, \gamma$ là ba nghiệm của phương trình:
$$t^3 + t^2 - 2t - 1 = 0$$
Do đó: $\alpha + \beta + \gamma = -1$; $\alpha\beta + \beta\gamma + \gamma\alpha = -2$; $\alpha\beta\gamma = 1$.

Sử dụng hằng đẳng thức $(x + y + z)^3 = x^3 + y^3 + z^3 - 3xyz + 3(x + y + z)(xy + yz + zx)$ ta có:
$$B^3 = -2 - 3 + 3B\left(\sqrt[3]{\alpha\beta^2\gamma} + \sqrt[3]{\alpha^2\beta\gamma} + \sqrt[3]{\alpha\beta\gamma^2}\right) = -5 + 3AB$$
$$A^3 = -4 + 3AB$$

Suy ra:
$$A^3 B^3 = (3AB - 5)(3AB - 4) \iff (AB - 3)^3 + 7 = 0 \iff AB = 3 - \sqrt[3]{7}$$

Vậy $A^3 = -4 + 3AB = 5 - 3\sqrt[3]{7}$, suy ra điều phải chứng minh.

**Nhận xét** *(Nguyễn Văn Mậu)*: Các bạn gửi bài về đều có lời giải đúng và dùng định lí Vi-ét cho phương trình bậc ba; cách dùng trực tiếp các hằng đẳng thức đại số quá dài dòng.

---

## Bài T8/197

**Đề bài:** Xét các số thực $a, b, c$ ($a \ne 0$) sao cho phương trình
$$a(ax^2 + bx + c)^2 + b(ax^2 + bx + c) + c = 0 \qquad (1)$$
vô nghiệm. Chứng minh rằng $ac > 0$.

**Lời giải:**

*Cách 1 (sử dụng tính chất liên tục của đa thức):*

Nếu $f(x) = ax^2 + bx + c = 0$ vô nghiệm thì $\Delta = b^2 - 4ac < 0 \Leftrightarrow ac > \dfrac{b^2}{4} \ge 0$ (đpcm).

Nếu $f(x)$ có nghiệm $x_0$, ta xét 2 trường hợp:
1. $a > 0$: Khi đó phương trình $f(f(x)) = 0$ vô nghiệm $\Leftrightarrow f(f(x)) > 0\ \forall x \in \mathbb{R}$. Từ đó $c = f(f(x_0)) > 0$ và $ac > 0$.
2. $a < 0$: Thì $f(f(x)) < 0\ \forall x \in \mathbb{R}$. Từ đó $c = f(f(x_0)) < 0$, nên $ac > 0$.

*Cách 2 (sử dụng tính chất của tam thức bậc hai):*

Nếu $ac = 0 \Leftrightarrow c = 0$ (vì $a \ne 0$) nên phương trình $(1)$ có nghiệm $x = 0$, trái với giả thiết.

Nếu $ac < 0$ thì $f(x)$ có hai nghiệm trái dấu $x_1 < 0 < x_2$ nên $ax_1$ và $ax_2$ trái dấu. Giả sử $ax_1 > 0$. Suy ra $a(c - x_1) = ac - ax_1 < 0$. Do đó phương trình $ax^2 + bx + c = x_1 \Leftrightarrow ax^2 + bx + c - x_1 = 0$ có nghiệm (vì $\Delta = b^2 - 4a(c - x_1) > 0$). Gọi $x_3$ là nghiệm. Khi đó:
$$a(ax_3^2 + bx_3 + c)^2 + b(ax_3^2 + bx_3 + c) + c = ax_1^2 + bx_1 + c = 0,$$
trái với giả thiết. Vậy $ac > 0$ (đpcm).

**Nhận xét** *(Nguyễn Văn Mậu)*:
1. Nhiều bạn nhầm lẫn khi coi điều kiện vô nghiệm của $at^2 + bt + c = 0$ (với $t = ax^2 + bx + c$) là $\Delta = b^2 - 4ac < 0$.
2. Bạn *Nguyễn Huy Toàn* ($10^A$ ĐHTH HN) mở rộng bài toán: Cho hai đa thức $f(x), g(x)$ có bậc chẵn ($> 0$) và có các hệ số cao nhất và tự do như nhau. Biết $g(f(x)) = 0$ vô nghiệm. Chứng minh rằng hệ số tự do và hệ số cao nhất của hai đa thức đó cùng dấu.
3. Mở rộng trực tiếp đặt ra cho bạn đọc: *Cho đa thức $P(x)$ (bậc $> 1$) có ít nhất hai nghiệm và phương trình $P(P(x)) = 0$ vô nghiệm. Chứng minh rằng các nghiệm của $P(x)$ cùng dấu.*

---

## Bài T9/197

**Đề bài:** Cho hai điểm $A, B$ cố định trên đường tròn tâm $O$ và một điểm $C$ chuyển động trên đường tròn đó. Tìm quỹ tích trọng tâm tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-02-t9-197.svg' | relative_url }}" alt="Hình vẽ Bài T9/197">
  <figcaption>Hình vẽ Bài T9/197</figcaption>
</figure>

**Lời giải:**

Đặt $R$ là bán kính đường tròn $(O)$. Gọi $M$ là trung điểm của $AB$; $G$ là trọng tâm tam giác $ABC$, ta có $G$ nằm giữa $C, M$ sao cho $GC = 2GM$. Lấy điểm $I$ nằm giữa $O, M$ sao cho $IO = 2IM$, ta có $IG \parallel OC$ (định lí Ta-lét đảo), suy ra:
$$\frac{IG}{OC} = \frac{MI}{MO} = \frac{1}{3} \quad \text{hay} \quad IG = \frac{R}{3} \quad \text{và } G \in \left(I;\ \frac{R}{3}\right).$$

Gọi $A_1, B_1$ là các giao điểm của $AB$ với $\left(I; \dfrac{R}{3}\right)$.

*Đảo lại,* lấy điểm $G' \in \left(I; \dfrac{R}{3}\right)$ sao cho $G'$ khác $A_1, B_1$. Gọi $C'$ là giao điểm của tia $MG'$ với $(O)$. Gọi $G_1$ là trọng tâm $\triangle ABC'$, ta có $G_1$ nằm trên tia $MC'$ $(1)$. Mặt khác, theo phần thuận ta có $G_1 \in \left(I; \dfrac{R}{3}\right)$; kết hợp với $(1)$ ta có $G_1 \equiv G'$, hay $G'$ là một điểm của quỹ tích.

Vậy quỹ tích là đường tròn $\left(I; \dfrac{R}{3}\right)$ trừ hai điểm $A_1, B_1$.

**Nhận xét** *(Đặng Viễn)*: Có 164 bạn giải bài này và giải đúng; nhiều bạn ở Bắc Thái, Hải Phòng, Quảng Ngãi và Thanh Hóa có lời giải tốt, ngắn gọn.

---

## Bài T10/197

**Đề bài:** Xét điểm $M$ nằm bên trong tứ diện đều $ABCD$. Gọi $A', B', C', D'$ là hình chiếu vuông góc của $M$ trên các mặt của tứ diện; $I$ là trọng tâm của tứ diện $A'B'C'D'$. Chứng minh rằng $MI$ luôn đi qua một điểm cố định khi $M$ di động.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-03-t10-197.svg' | relative_url }}" alt="Hình vẽ Bài T10/197">
  <figcaption>Hình vẽ Bài T10/197</figcaption>
</figure>

**Lời giải:**

Qua $M$ kẻ các đường thẳng tương ứng song song với các cạnh của $ABCD$. Gọi tập hợp các giao điểm của chúng với các mặt của $ABCD$ là $E = \{A_1, A_2, A_3, B_1, B_2, B_3, \dots, D_1, D_2, D_3\}$.

Xét mặt $(BCD)$ chẳng hạn, ta có các điểm $A_1, A_2, A_3 \in (BCD)$ sao cho $MA_1 \parallel AB$; $MA_2 \parallel AC$; $MA_3 \parallel AD$. Suy ra hình chóp $MA_1A_2A_3$ đều (do đồng dạng phối cảnh với $ABCD$, tâm đồng dạng là giao điểm của đường thẳng $MA$ với $(BCD)$). Kết hợp với $MA' \perp (A_1A_2A_3)$ ta có $A'$ là trọng tâm $\triangle A_1A_2A_3$ hay:
$$\overrightarrow{MA_1} + \overrightarrow{MA_2} + \overrightarrow{MA_3} = 3\overrightarrow{MA'}$$
Suy ra:
$$\sum_{X \in E} \overrightarrow{MX} = 3\left(\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} + \overrightarrow{MD'}\right) = 12\overrightarrow{MI} \qquad (1)$$
(vì $I$ là trọng tâm của $A'B'C'D'$).

Mặt khác, xét đỉnh $B$ chẳng hạn, ta có $BA \parallel MA_1$ với $A_1 \in (BCD)$; $BC \parallel MC_2$ với $C_2 \in (ABD)$; $BD \parallel MD_2$ với $D_2 \in (ABC)$. Như vậy $M, B, A_1, C_2, D_2$ là 5 đỉnh của một hình hộp trong đó $MB$ là một đường chéo và $MA_1, MC_2, MD_2$ là ba cạnh. Ta có:
$$\overrightarrow{MA_1} + \overrightarrow{MC_2} + \overrightarrow{MD_2} = \overrightarrow{MB}$$
Suy ra:
$$\sum_{X \in E} \overrightarrow{MX} = \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = 4\overrightarrow{MG} \qquad (2)$$
(vì $G$ là trọng tâm của $ABCD$).

Từ $(1)$ và $(2)$ ta có $\overrightarrow{MG} = 3\overrightarrow{MI}$, hay $M, G, I$ thẳng hàng. Mà $G$ cố định nên ta có điều phải chứng minh.

**Nhận xét** *(Đặng Viễn)*: Các bạn đều giải đúng nhưng nhiều bài trình bày dài và vẽ hình rườm rà; một số bạn ở Quảng Bình, Huế, Quảng Ngãi và Vĩnh Phú có lời giải rất gọn đẹp.

---

## Bài L1/197

**Đề bài:** Vật $B$ có khối lượng $m_B = 3m$ đứng yên ở chân mặt phẳng nghiêng. Vật $A$ có khối lượng $m_A = m$ chuyển động với vận tốc $\vec{v}_0$ trên mặt phẳng nằm ngang đến va chạm vào vật $B$ (H.1). Sau va chạm người ta thấy vật $A$ dừng lại, còn vật $B$ chuyển động lên mặt phẳng nghiêng đến độ cao $h_0$. Sau đó người ta hoán vị $A$ cho $B$, tức là để $A$ đứng yên ở chân mặt phẳng nghiêng còn vật $B$ chuyển động với vận tốc $\vec{v}_0$ đến đập vào $A$ (H.2). Hỏi sau va chạm vật $A$ lên được đến độ cao $h$ bằng bao nhiêu? Bỏ qua ma sát giữa vật và các mặt phẳng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-04-l1-197.svg' | relative_url }}" alt="Hình vẽ Bài L1/197">
  <figcaption>Hình vẽ Bài L1/197 (H.1 và H.2)</figcaption>
</figure>

**Lời giải:**

- **Trường hợp 1:** Xét sự va chạm trong hệ quy chiếu (HQC) gắn với mặt đất. Áp dụng định luật bảo toàn động lượng và chọn trục $x'x$ theo hướng $\vec{v}_0$ ta được (H.1):
  $$mv_0 + 0 = 0 + 3m u_B \implies u_B = \frac{v_0}{3}.$$
  Áp dụng định luật bảo toàn cơ năng:
  $$\frac{1}{2}(3m)\left(\frac{v_0^2}{9}\right) = (3m)g h_0 \implies h_0 = \frac{v_0^2}{18g} \qquad (1)$$
- **Trường hợp 2:** Lúc đầu ta xét sự va chạm trong HQC chuyển động với vận tốc $\vec{v}_0$. Trong HQC này vật $B$ đứng yên còn vật $A$ chuyển động với vận tốc $-\vec{v}_0$ đến va chạm vào $B$, giống như ở trường hợp 1. Do đó sau va chạm vật $A$ đứng yên trong HQC này. Bây giờ ta xác định vận tốc của $A$ trong HQC gắn với mặt đất. Áp dụng công thức cộng vận tốc ta được:
  $$\vec{u}_A = \vec{0} + \vec{v}_0 \implies u_A = v_0.$$
  Áp dụng định luật bảo toàn cơ năng ta được:
  $$h = \frac{v_0^2}{2g} \qquad (2)$$
  So sánh $(1)$ và $(2)$ ta được $h = 9h_0$.

**Nhận xét** *(OK)*: Có 30 em gửi bài giải, trong đó 10 em giải đúng (đến từ Nghệ An, Quy Nhơn, Quảng Bình, Thanh Hóa, Thái Bình, Bắc Thái, Hà Nội và Cần Thơ).

---

## Bài L2/197

**Đề bài:** Có 4 đèn và 1 điện kế được mắc vào 1 nguồn điện có hiệu điện thế $U = 24\text{ V}$ theo mạch vẽ ở hình bên. Cho biết công suất tiêu thụ theo thứ tự là $P_1 = 150\text{ W}$; $P_2 = 160\text{ W}$; $P_3 = 200\text{ W}$; $P_4 = 180\text{ W}$; $P_5 = 10\text{ W}$. Tính hiệu điện thế, cường độ dòng điện, điện trở ở mỗi đèn và điện kế.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/201/figures/fig-05-l2-197.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/197">
  <figcaption>Sơ đồ mạch điện Bài L2/197</figcaption>
</figure>

**Lời giải:**

Tổng công suất tiêu thụ ở mạch:
$$P = P_1 + P_2 + P_3 + P_4 + P_5 = 700\text{ W}$$
Cường độ dòng điện chính:
$$I = \frac{P}{U} = \frac{700}{24} = \frac{175}{6}\text{ A}$$

Từ $I = I_2 + I_4 \Rightarrow \dfrac{175}{6} = \dfrac{160}{U_2} + \dfrac{180}{U_4}$, suy ra:
$$U_4 = \frac{216 U_2}{35 U_2 - 192} \qquad (1)$$

Từ $I_5 = I_1 - I_2$ ta có:
$$\frac{P_5}{U_2 - U_4} = \frac{P_1}{U - U_2} - \frac{P_2}{U_2}$$
suy ra:
$$U_4 = \frac{(32 U_2 - 408) U_2}{31 U_2 - 384} \qquad (2)$$

Cân bằng $(1)$ và $(2)$ ta có:
$$14 U_2^2 - 339 U_2 + 2016 = 0$$
Phương trình này có 2 nghiệm: $U_2 = \dfrac{96}{7}\text{ V}$ và $U_2 = 10{,}5\text{ V}$ (nghiệm này bị loại vì ứng với $U_4 = 12{,}9\text{ V} > U_2$, dòng $I_5$ đi từ dưới lên).

Với $U_2 = \dfrac{96}{7}\text{ V}$, suy ra:
$$U_4 = \frac{72}{7}\text{ V},\quad U_1 = \frac{72}{7}\text{ V},\quad U_3 = \frac{96}{7}\text{ V},\quad U_5 = \frac{24}{7}\text{ V} \text{ (bản in ghi } \frac{35}{12}\text{ V)}.$$

Áp dụng công thức $I = \dfrac{P}{U}$ và $R = \dfrac{U^2}{P}$, suy ra:
- $I_1 = \dfrac{175}{12}\text{ A} \approx 14{,}6\text{ A}$, $R_1 \approx 0{,}71\,\Omega$;
- $I_2 \approx 11{,}7\text{ A}$, $R_2 \approx 1{,}18\,\Omega$;
- $I_3 \approx 14{,}6\text{ A}$, $R_3 \approx 0{,}94\,\Omega$;
- $I_4 = 17{,}5\text{ A}$, $R_4 \approx 0{,}59\,\Omega$;
- $I_5 \approx 2{,}92\text{ A}$, $R_5 \approx 1{,}17\,\Omega$.

**Nhận xét** *(MT)*: Có 15 em gửi bài giải, trong đó 9 em có lời giải tốt (đến từ Nghệ An, Hà Nội, Thái Bình và Hải Hưng).
