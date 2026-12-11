---
layout: thtt_article
title: "Ứng dụng của một bất đẳng thức"
slug: "01-ung-dung-cua-mot-bat-dang-thuc"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (Hải Phòng)"
issue: 215
month: "5"
year: 1995
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/215/01-ung-dung-cua-mot-bat-dang-thuc/
---

Trong chương trình toán cấp 2 có một bất đẳng thức quen thuộc mà việc ứng dụng của nó trong khi giải các bài tập đại số và hình học rất có hiệu quả. Tôi thường gọi đó là *"bất đẳng thức kép"*. Bất đẳng thức đó như sau: $\forall a, b$, có
$$a^2 + b^2 \ge \frac{(a + b)^2}{2} \ge 2ab \qquad (*)$$

Dễ thấy $(*) \Leftrightarrow \begin{cases} 2(a^2 + b^2) \ge (a + b)^2 & (1) \\ (a + b)^2 \ge 4ab & (2) \\ a^2 + b^2 \ge 2ab & (3) \end{cases}$

Cả 3 bất đẳng thức trên đều tương đương với $(a - b)^2 \ge 0$ và do đó chúng xảy ra đẳng thức khi và chỉ khi $a = b$.

Ý nghĩa của $(*)$ là nêu lên một quan hệ giữa tổng 2 số với tích của chúng hoặc với tổng các bình phương của 2 số đó. Sau đây là các ví dụ minh họa cho việc vận dụng bất đẳng thức $(*)$.

---

## I. Các ví dụ đại số

### Ví dụ 1
Cho $a + b = 1$. Chứng minh rằng:
$$a^2 + b^2 \ge \frac{1}{2}; \qquad a^4 + b^4 \ge \frac{1}{8}; \qquad a^8 + b^8 \ge \frac{1}{128}.$$

**Giải:** Áp dụng bất đẳng thức $(1)$ và giả thiết, ta có:
$$a^2 + b^2 \ge \frac{(a + b)^2}{2} = \frac{1}{2},$$
$$a^4 + b^4 \ge \frac{(a^2 + b^2)^2}{2} \ge \frac{(1/2)^2}{2} = \frac{1}{8},$$
$$a^8 + b^8 \ge \frac{(a^4 + b^4)^2}{2} \ge \frac{(1/8)^2}{2} = \frac{1}{128}.$$
Các bất đẳng thức trở thành đẳng thức khi $a = b = \dfrac{1}{2}$.

### Ví dụ 2
Cho $a, b, c > 0$. Chứng minh rằng:
$$(a + b)(b + c)(c + a) \ge 8abc.$$

**Giải:** Áp dụng bất đẳng thức $(2)$ ta có:
$$\begin{cases} (a + b)^2 \ge 4ab, \\ (b + c)^2 \ge 4bc, \\ (c + a)^2 \ge 4ca. \end{cases}$$
Suy ra $\bigl((a + b)(b + c)(c + a)\bigr)^2 \ge 64a^2b^2c^2$ (vì $a, b, c > 0$) $\Rightarrow (a + b)(b + c)(c + a) \ge 8abc$ (vì $(a + b)(b + c)(c + a) > 0$ và $8abc > 0$). Có đẳng thức khi $a = b = c$.

### Ví dụ 3
Chứng minh rằng $\forall a, b, c$ ta có:
$$a^2 + b^2 + c^2 \ge ab + bc + ca.$$

**Giải:** Áp dụng bất đẳng thức $(3)$ ta có:
$$\begin{cases} a^2 + b^2 \ge 2ab, \\ b^2 + c^2 \ge 2bc, \\ c^2 + a^2 \ge 2ca. \end{cases}$$
$\Rightarrow 2(a^2 + b^2 + c^2) \ge 2(ab + bc + ca) \Rightarrow$ đpcm. Có đẳng thức khi $a = b = c$.

### Ví dụ 4
Chứng minh rằng $\forall a, b, c, d$ ta có:
$$a^4 + b^4 + c^4 + d^4 \ge 4abcd.$$

**Giải:** Áp dụng bất đẳng thức $(3)$ ta có:
$$a^4 + b^4 + c^4 + d^4 \ge 2a^2b^2 + 2c^2d^2 = 2(a^2b^2 + c^2d^2).$$
Lại theo $(3)$: $a^2b^2 + c^2d^2 \ge 2abcd$. Từ hai kết quả trên ta suy ra điều phải chứng minh.

### Ví dụ 5
Cho $a + b + c + d = 2$. Chứng minh rằng:
$$a^2 + b^2 + c^2 + d^2 \ge 1.$$

**Giải:** Áp dụng bất đẳng thức $(3)$ ta có:
$$a^2 + b^2 \ge 2ab, \quad b^2 + c^2 \ge 2bc, \quad c^2 + d^2 \ge 2cd,$$
$$a^2 + c^2 \ge 2ac, \quad a^2 + d^2 \ge 2ad, \quad b^2 + d^2 \ge 2bd.$$
Cộng vế theo vế suy ra:
$$3(a^2 + b^2 + c^2 + d^2) \ge 2(ab + ac + ad + bc + bd + cd)$$
$$\Rightarrow 4(a^2 + b^2 + c^2 + d^2) \ge (a + b + c + d)^2 = 2^2 = 4 \Rightarrow a^2 + b^2 + c^2 + d^2 \ge 1 \text{ (đpcm)}.$$
Có đẳng thức khi $a = b = c = d = \dfrac{1}{2}$.

Sau đây ta sẽ áp dụng các bất đẳng thức $(1), (2), (3)$ vào việc giải các bài tập phức tạp hơn.

### Ví dụ 6
Cho $a, b, c > 0$ và $a + b + c = 1$. Chứng minh rằng $b + c \ge 16abc$.

**Giải:** Từ giả thiết ta có:
$$1 = (a + (b + c))^2 \ge 4a(b + c) \quad (\text{theo } (2))$$
$$\Rightarrow b + c \ge 4a(b + c)^2 \quad (\text{do } b + c > 0).$$
Lại theo $(2)$: $(b + c)^2 \ge 4bc$. Từ hai kết quả trên suy ra:
$$b + c \ge 4a \cdot 4bc = 16abc \text{ (đpcm)}.$$
Đẳng thức xảy ra khi $\begin{cases} a = b + c \\ b = c \end{cases} \Leftrightarrow \begin{cases} a = 1/2 \\ b = c = 1/4. \end{cases}$

### Ví dụ 7
Chứng minh rằng $\forall a, b, c$ ta có:
$$(a + b)^2(b + c)^2 \ge 4abc(a + b + c).$$

**Giải:** Ta có:
$$(a + b)^2(b + c)^2 = (ab + ac + b^2 + bc)^2 = \bigl(ac + (a + b + c)b\bigr)^2.$$
Áp dụng bất đẳng thức $(2)$ cho 2 số $ac$ và $(a + b + c)b$, ta có:
$$\bigl(ac + (a + b + c)b\bigr)^2 \ge 4abc(a + b + c) \Rightarrow \text{đpcm}.$$
Đẳng thức xảy ra khi $ac = b(a + b + c)$.

### Ví dụ 8
Cho $a_1, a_2, \dots, a_n \in [0, 1]$. Chứng minh:
$$(1 + a_1 + a_2 + \dots + a_n)^2 \ge 4(a_1^2 + a_2^2 + \dots + a_n^2).$$

**Giải:** Áp dụng bất đẳng thức $(2)$ cho 2 số $1$ và $a_1 + a_2 + \dots + a_n$, ta được:
$$(1 + a_1 + a_2 + \dots + a_n)^2 \ge 4(a_1 + a_2 + \dots + a_n).$$
Do $a_i \in [0; 1]$ với $i = 1, 2, \dots, n$, nên suy ra $a_i \ge a_i^2$. Từ hai kết quả trên ta có đpcm. Đẳng thức xảy ra chẳng hạn khi $a_1 = a_2 = \dots = a_{n-1} = 0$ và $a_n = 1$.

### Ví dụ 9
Cho $a, b > 0$ và $a + b = 1$. Chứng minh:
$$\left(a + \frac{1}{a}\right)^2 + \left(b + \frac{1}{b}\right)^2 \ge 12{,}5.$$

**Giải:** Áp dụng bất đẳng thức $(1)$ cho hai số $a + \dfrac{1}{a}$ và $b + \dfrac{1}{b}$, ta có:
$$\left(a + \frac{1}{a}\right)^2 + \left(b + \frac{1}{b}\right)^2 \ge \frac{\left(a + \dfrac{1}{a} + b + \dfrac{1}{b}\right)^2}{2} = \frac{\left(a + b + \dfrac{a + b}{ab}\right)^2}{2} = \frac{\left(1 + \dfrac{1}{ab}\right)^2}{2} \quad (*)$$
Lại áp dụng $(2)$: $(a + b)^2 \ge 4ab \Rightarrow 1 \ge 4ab \Rightarrow \dfrac{1}{ab} \ge 4$.

Do đó: $\dfrac{\left(1 + \dfrac{1}{ab}\right)^2}{2} \ge \dfrac{(1 + 4)^2}{2} = \dfrac{25}{2} = 12{,}5$. Kết hợp với $(*)$ ta có đpcm. Đẳng thức xảy ra khi $a = b = \dfrac{1}{2}$.

### Ví dụ 10
Cho $a, b, c$ là các số thỏa mãn:
$$\begin{cases} a + b + c = 2, \\ a^2 + b^2 + c^2 = 2. \end{cases}$$
Chứng minh rằng $a, b, c \in \left[0;\, \dfrac{4}{3}\right]$.

**Giải:** Ta sẽ chứng minh cho $0 \le a \le \dfrac{4}{3}$, còn đối với $b$ và $c$ thì tương tự. Theo $(1)$ ta có:
$$2(b^2 + c^2) \ge (b + c)^2 \Rightarrow 2(2 - a^2) \ge (2 - a)^2 \Rightarrow 4 - 2a^2 \ge 4 - 4a + a^2 \Rightarrow 3a^2 - 4a \le 0.$$
Giải bất phương trình cuối theo $a$, ta được $0 \le a \le \dfrac{4}{3} \Rightarrow$ đpcm.

---

## II. Các ví dụ hình học

Trên đây là các ví dụ vận dụng bất đẳng thức $(*)$ vào việc giải các bài toán đại số. Tiếp theo là các ví dụ minh họa cho việc vận dụng $(*)$ để giải một số bài toán hình học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/215/figures/fig-01-tu-giac-abcd.svg' | relative_url }}" alt="Hình 1 — Tứ giác lồi ABCD có hai đường chéo AC, BD cắt nhau tại O">
  <figcaption>Hình 1</figcaption>
</figure>

### Ví dụ 11
Cho tứ giác lồi $ABCD$ có tổng hai đường chéo bằng $d$. Chứng minh rằng $S \le \dfrac{d^2}{8}$ ($S$ là diện tích của tứ giác).

**Giải:** Ta có $S \le \dfrac{1}{2} AC \cdot BD$. Theo bất đẳng thức $(2)$ thì:
$$AC \cdot BD \le \frac{(AC + BD)^2}{4} = \frac{d^2}{4}.$$
Từ 2 kết quả trên suy ra $S \le \dfrac{d^2}{8}$ (đpcm). Đẳng thức xảy ra khi $\begin{cases} AC \perp BD, \\ AC = BD. \end{cases}$

### Ví dụ 12
Hai đường chéo của tứ giác lồi $ABCD$ cắt nhau tại $O$. Biết $S(AOB) = 4$, $S(COD) = 9$. Chứng minh rằng $S(ABCD) \ge 25$.

**Giải** *(xem hình 1)*: Ta có:
$$\frac{S(AOB)}{S(BOC)} = \frac{AO}{OC} = \frac{S(AOD)}{S(COD)} \Rightarrow S(BOC) \cdot S(AOD) = S(AOB) \cdot S(COD) = 4 \cdot 9 = 36.$$
Mà theo $(2)$ thì:
$$\bigl(S(BOC) + S(AOD)\bigr)^2 \ge 4 S(BOC) \cdot S(AOD) = 4 \cdot 36 = 144 \Rightarrow S(BOC) + S(AOD) \ge 12.$$
Vậy $S(ABCD) \ge 4 + 9 + 12 = 25$. Đẳng thức xảy ra khi $S(BOC) = S(AOD)$ hay $AB \parallel CD$.

### Ví dụ 13
Trong tứ giác lồi $ABCD$ với diện tích $S$ có điểm $O$ thỏa mãn $OA^2 + OB^2 + OC^2 + OD^2 = 2S$. Chứng minh $ABCD$ là hình vuông nhận $O$ làm tâm.

**Giải** *(xem hình 1)*: Ta có:
$$S(AOB) \le \frac{1}{2} OA \cdot OB, \quad S(BOC) \le \frac{1}{2} OB \cdot OC, \quad S(COD) \le \frac{1}{2} OC \cdot OD, \quad S(DOA) \le \frac{1}{2} OD \cdot OA.$$
Suy ra:
$$S(ABCD) \le \frac{1}{2}(OA \cdot OB + OB \cdot OC + OC \cdot OD + OD \cdot OA)$$
$$\le \frac{1}{2} \cdot \frac{1}{2}(OA^2 + OB^2 + OB^2 + OC^2 + OC^2 + OD^2 + OD^2 + OA^2) \quad (\text{do } (3))$$
$$= \frac{1}{2}(OA^2 + OB^2 + OC^2 + OD^2) \overset{(\text{gt})}{=} \frac{1}{2} \cdot 2S = S.$$
Ta thấy điều này chỉ xảy ra khi các bất đẳng thức đều trở thành đẳng thức, nghĩa là phải có:
$$\begin{cases} OA \perp OB, \; OB \perp OC, \; OC \perp OD, \; OD \perp OA, \\ OA = OB = OC = OD \end{cases} \Leftrightarrow ABCD \text{ là hình vuông nhận } O \text{ làm tâm.}$$

### Ví dụ 14
Cho tứ giác lồi $ABCD$ có diện tích $S = 32$; tổng $AB + BD + DC = 16$. Tính $BD$.

**Giải** *(xem hình 1)*: Ta có:
$$S(ABCD) = S(ABD) + S(BDC) \le \frac{1}{2} AB \cdot BD + \frac{1}{2} BD \cdot DC = \frac{1}{2} BD(AB + CD).$$
Sử dụng bất đẳng thức $(2)$ cho 2 số $BD$ và $AB + CD$ ta có:
$$32 \le \frac{1}{2} BD(AB + CD) \le \frac{1}{2} \cdot \frac{1}{4} (BD + AB + CD)^2 \overset{(\text{gt})}{=} \frac{1}{2} \cdot \frac{1}{4} \cdot 16^2 = 32.$$
Điều này chỉ xảy ra khi các bất đẳng thức đều trở thành đẳng thức, nghĩa là phải có $BD = AB + CD$, mà $BD + AB + CD = 16 \Rightarrow BD = 8$.

---

## III. Bài tập đề nghị

Cuối cùng, để kết thúc bài viết này, đề nghị các bạn vận dụng bất đẳng thức $(*)$ giải các bài tập sau:

1. Cho $a + b = 2$. Chứng minh rằng $a^4 + b^4 \ge 2$.
2. Cho $a, b, c \in (0; 1)$. Chứng minh rằng:
   a) $a(1 - a) \le \dfrac{1}{4}$;
   b) Các bất đẳng thức $a(1 - b) > \dfrac{1}{4}$, $b(1 - c) > \dfrac{1}{4}$, $c(1 - a) > \dfrac{1}{4}$ không đồng thời xảy ra.
3. Cho $a_1, a_2, \dots, a_n > 0$ và $a_1 a_2 \dots a_n = \dfrac{1}{n}$ *(nguyên văn trên báo in; điều kiện đúng cho bất đẳng thức là $a_1 a_2 \dots a_n = 1$)*. Chứng minh $(a_1 + 1)(a_2 + 1)\dots(a_n + 1) \ge 2^n$.
4. Chứng minh $\dfrac{a}{b + c} + \dfrac{b}{c + d} + \dfrac{c}{d + a} + \dfrac{d}{a + b} \ge 2$, với $a, b, c, d > 0$.
5. Chứng minh $\dfrac{a + c}{a + b} + \dfrac{b + d}{b + c} + \dfrac{c + a}{c + d} + \dfrac{d + b}{d + a} \ge 4$, với $a, b, c, d > 0$.
6. Cho $a > b > 0$. Chứng minh rằng $a + \dfrac{1}{(a - b)b} \ge 3$.
7. Cho $a, b, c, d \ge 0$. Chứng minh rằng:
   a) $a^2 + b^2 + c^2 + d^2 \ge (a + b)(c + d)$;
   b) $(a^2 + 1)(b^2 + 2)(c^2 + 4)(d^2 + 8) \ge (ac + 2)^2 (bd + 4)^2$.
8. Chứng minh rằng một tứ giác lồi có diện tích $S$ và 4 cạnh $a, b, c, d$ là hình vuông khi và chỉ khi $a^4 + b^4 + c^4 + d^4 = 4S^2$.
9. Cho tứ giác lồi $ABCD$ có 4 cạnh là $a, b, c, d$. Chứng minh rằng $S(ABCD) \le \dfrac{p^2}{4}$ ($p$ là nửa chu vi).
10. Cho $\triangle ABC$ có diện tích bằng $1$. Lấy các điểm $K, L, M$ lần lượt trên các cạnh $BC, CA, AB$. Chứng minh rằng trong các $\triangle AML, BKM, CLK$ có ít nhất một tam giác với diện tích $\le \dfrac{1}{4}$.
