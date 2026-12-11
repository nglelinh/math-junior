---
layout: thtt_article
title: "Về chứng minh phản chứng"
slug: "10-ve-chung-minh-phan-chung"
section: "Tìm hiểu sâu toán học phổ thông"
author: "Nguyễn Đức Thuần"
issue: 138
month: "7–8"
year: 1984
magazine_pages: "15–16"
lang: vi
permalink: /thtt/138/10-ve-chung-minh-phan-chung/
---

Trên báo *Toán học và Tuổi trẻ*, chúng ta đã đề cập tới một loại chứng minh, đó là loại chứng minh gián tiếp. Thuộc loại chứng minh gián tiếp, có phép chứng minh phản chứng. Trong sách giáo khoa toán, người ta đã trình bày phép chứng minh phản chứng giúp các bạn chứng minh một số mệnh đề toán học ngay từ khi các bạn học toán ở lớp dưới, khi các bạn mới học hình học chẳng hạn.

Muốn dùng được phép chứng minh phản chứng, chúng ta cần biết *phủ định mệnh đề*. Chẳng hạn, đối với «$x > y$» $(1)$ thì phủ định của nó là: «$x \le y$». Chú ý rằng «$x < y$» cũng như «$x = y$» là trái với $(1)$. Đề toán sau đây: «Cho 3 đường thẳng $a, b$ và $c$, trong đó $a \parallel c$ và $b \parallel c$, chứng minh $a \parallel b$» thực chất là luận đề (mệnh đề cần chứng minh) sau đây: «Nếu có 3 đường thẳng $a, b, c$ mà $a \parallel c$ và $b \parallel c$ thì $a \parallel b$». Phủ định của nó là: «Có 3 đường thẳng $a, b, c$, $a \parallel c$ và $b \parallel c$ mà $a$ không song song với $b$». Chú ý rằng «$a$ không song song với $b$» là phủ định kết luận «$a \parallel b$», chứ không phải là phủ định toàn bộ luận đề. *Như vậy, muốn phủ định luận đề như trên, người ta ghép tất cả giả thiết của luận đề với phủ định kết luận của nó.*[^1]

Khi chứng minh phản chứng, chúng ta cần tiến hành theo 3 bước:

- **Bước 1:** Phủ định luận đề. Bước này được gọi là *bước giả sử*.
- **Bước 2:** Rút ra điều vô lý. Bước này được gọi là *bước truy nguyên*.
- **Bước 3:** *Bước kết luận*.

**Ví dụ 1.** Chứng minh rằng, nếu một đường thẳng mà song song với một đường thẳng bất kỳ của một mặt phẳng không chứa nó thì nó song song với chính mặt phẳng đó ($a \parallel b,\; b \subset (P)$ và $a \not\subset (P) \Rightarrow a \parallel (P)$).

1. Giả sử với giả thiết như vậy mà $a$ không song song với $(P)$, có nghĩa là $a \times (P)$ (tức $a$ cắt $(P)$).
2. Gọi $(Q)$ là mặt phẳng $(a, b)$. Như vậy $b$ sẽ là giao tuyến của $(P)$ và $(Q)$. Nếu $a \times (P)$, thì $a$ phải cắt giao tuyến $b$, tức là $a \times b$! Trái với giả thiết $a \parallel b$.
3. Sở dĩ có điều mâu thuẫn trên là do ta đã giả sử $a \times (P)$. Vậy $a \parallel (P)$.

Muốn chứng minh phản chứng, ta phủ định luận đề rồi từ đó suy ra sự vô lý. Sự vô lý có thể là do điều suy ra trái với giả thiết; có thể trái với một điều đúng (định nghĩa, tiên đề, định lý, mệnh đề đúng đã được chứng minh); có thể sự vô lý do hai điều trái nhau, v.v... Cũng có khi, muốn chứng minh phản chứng, người ta chỉ phủ định kết luận rồi suy ra điều trái với giả thiết.

Người ta thường dùng 5 hình thức chứng minh phản chứng sau đây:[^2]

### 1. Phủ định luận đề rồi suy ra điều trái với giả thiết
*(Xem ví dụ 1).*

### 2. Phủ định luận đề rồi suy ra điều trái với một điều đúng nào đó

**Ví dụ 2.** Chứng minh rằng nếu $a^2 + b^2 = c^2 + d^2 = 1$ thì ta có $|ac + bd| \le 1$.

**Giải.**
1. Giả sử với giả thiết như vậy mà $|ac + bd| > 1$.
2. Nếu đặt $a = \cos\varphi$ thì vì $a^2 + b^2 = 1$ nên $b = \sin\varphi$. Nếu đặt $c = \cos\alpha$ thì vì $c^2 + d^2 = 1$ nên $d = \sin\alpha$. Do đó:
   $$|ac + bd| = |\cos\varphi\cos\alpha + \sin\varphi\sin\alpha| = |\cos(\varphi - \alpha)| > 1.$$
3. Điều trên là vô lý vì $|\cos x| \le 1$. Vậy điều giả sử không thể tồn tại và ta có $|ac + bd| \le 1$.

### 3. Phủ định luận đề rồi suy ra hai điều trái nhau

**Ví dụ 3.** Chứng tỏ rằng phương trình:

$$(x - a)(x - b) + (x - b)(x - c) + (x - c)(x - a) = 0$$

bao giờ cũng có nghiệm.

**Giải.**
1. Giả sử phương trình trên vô nghiệm. Khai triển, ta được phương trình tương đương với phương trình đã cho:
   $$3x^2 - 2(a + b + c)x + (ab + ac + bc) = 0.$$
2. Nếu phương trình vô nghiệm thì
   $$\Delta = 4(a + b + c)^2 - 12(ab + ac + bc) < 0. \tag{1}$$
   Nhưng biến đổi, ta thấy:
   $$\Delta = 2\left[(a - b)^2 + (a - c)^2 + (b - c)^2\right] \ge 0. \tag{2}$$
3. Mâu thuẫn! $(1)$ và $(2)$ là phủ định của nhau. Vậy điều giả sử không thể có, có nghĩa là phương trình đã cho có nghiệm.

### 4. Phủ định kết luận của luận đề rồi suy ra điều trái với giả thiết

**Ví dụ 4.** Chứng minh rằng nếu $a^2, b^2, c^2$ là ba số hạng liên tiếp theo thứ tự ấy của một cấp số cộng thì $\dfrac{1}{b + c}, \dfrac{1}{c + a}, \dfrac{1}{a + b}$ cũng là ba số hạng liên tiếp theo thứ tự ấy của một cấp số cộng.

**Giải.**
1. Giả sử ba số $\dfrac{1}{b + c}, \dfrac{1}{c + a}, \dfrac{1}{a + b}$ không là ba số hạng liên tiếp của một cấp số cộng.
2. Nếu thế thì:
   $$\frac{1}{c + a} - \frac{1}{b + c} \ne \frac{1}{a + b} - \frac{1}{c + a}$$
   $$\frac{b - a}{(c + a)(b + c)} \ne \frac{c - b}{(a + b)(c + a)}$$
   $$(b - a)(a + b)(c + a) \ne (c + a)(b + c)(c - b)$$
   $$b^2 - a^2 \ne c^2 - b^2.$$
   Điều sau cùng này chứng tỏ rằng $a^2, b^2, c^2$ không là ba số hạng liên tiếp của một cấp số cộng. Trái với giả thiết!
3. Mâu thuẫn! Vậy điều giả sử không thể tồn tại, nghĩa là ba số đã cho sau là ba số hạng liên tiếp của một cấp số cộng.

### 5. Phủ định luận đề suy ra kết luận của luận đề

**Ví dụ 5.** Cho một tứ diện có cặp cạnh đối vuông góc với nhau từng đôi một $OABC$. Chứng minh $H$ là trực tâm của $\triangle ABC$ khi và chỉ khi $OH \perp (ABC)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/138/figures/fig-10-h1.svg' | relative_url }}" alt="Tứ diện trực tâm OABC với đường cao OH vuông góc với mặt phẳng (ABC)">
  <figcaption>Tứ diện $OABC$ có $OH \perp (ABC)$ và trực tâm $H$ của $\triangle ABC$</figcaption>
</figure>

**Giải.**

*I. Chứng minh rằng nếu $H$ là trực tâm của $\triangle ABC$ thì $OH \perp (ABC)$:* dễ dàng, chứng minh trực tiếp suy từ giả thiết ra kết luận.

*II. Chứng minh $OH \perp (ABC)$ thì $H$ là trực tâm của $\triangle ABC$:*
1. Giả sử rằng với giả thiết $OA \perp BC,\; AB \perp OC$ và $OH \perp (ABC)$ mà $H$ không phải là trực tâm của $\triangle ABC$.
2. Như thế thì tồn tại trực tâm $H'$ của $\triangle ABC$. Theo chứng minh phần I ta có $OH' \perp (ABC)$. Nhưng, ở đây $OH \perp (ABC)$. Từ một điểm ngoài mặt phẳng, chỉ có một đường thẳng qua nó vuông góc với mặt phẳng mà thôi. Do đó $H \equiv H'$.
3. Như vậy $H$ là trực tâm của $\triangle ABC$.

---

Trên đây đã trình bày với các bạn 5 hình thức chứng minh phản chứng.[^3] Cùng một bài toán, các bạn có thể dùng hình thức này hoặc hình thức khác. Cùng một bài toán, các bạn có thể dùng phép chứng minh phản chứng hoặc chứng minh trực tiếp. Tuy nhiên, có nhiều bài toán dùng phép chứng minh phản chứng thì dễ mà chứng minh trực tiếp thì khó, và ngược lại. Nắm vững các hình thức chứng minh phản chứng giúp các bạn có thêm khả năng tìm con đường dễ hơn để đi đến đích.

[^1]: Đối với các bạn đã quen ít nhiều với lôgích thì ta có thể giải thích được dễ dàng. Gọi $G$ là giả thiết và $K$ là kết luận thì hình thức của luận đề là $G \Rightarrow K$. Do đó, phủ định của nó là $\overline{G \Rightarrow K}$. Ta biến đổi: $\overline{G \Rightarrow K} = \overline{\overline{G} \lor K} = G\overline{K}$.
[^2]: Xem Nguyễn Đức Thuần trong *«Suy luận và chứng minh»*, ĐHSPHN, 1980.
[^3]: 5 hình thức phản chứng viết theo ký hiệu lôgích là: 1) $G\overline{K} \Rightarrow \overline{G}$; 2) $G\overline{K} \Rightarrow \overline{Đ}$; 3) $G\overline{K} \Rightarrow C\overline{C}$; 4) $\overline{K} \Rightarrow \overline{G}$; 5) $G\overline{K} \Rightarrow K$. Dễ chứng minh các mệnh đề trên đều tương đương với $G \Rightarrow K$.
