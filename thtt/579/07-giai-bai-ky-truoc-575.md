---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 575 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-575"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 579
month: 9
year: 2025
magazine_pages: "20–28"
pages: "20–28"
lang: vi
permalink: /thtt/579/giai-bai-ky-truoc-575/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/photos/sec-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/575

**Đề bài.** Cho các số nguyên dương $$x, y, z, t$$ thỏa mãn $$2025xy = 2026zt$$. Hỏi tổng $$S = 2025(x^2 + y^2) + 2026(z^2 + t^2)$$ là số nguyên tố hay hợp số?

**Lời giải.** Ta dùng bổ đề: *Nếu bốn số nguyên dương $$a, b, c, d$$ thỏa mãn $$ab = cd$$ thì $$a + b + c + d$$ là hợp số.*

*Chứng minh bổ đề.* Đặt $$t = \gcd(a, c)$$, viết $$a = mt$$, $$c = nt$$ với $$(m, n) = 1$$. Từ $$ab = cd$$ có $$mb = nd$$. Vì $$(m, n) = 1$$ nên $$n \mid b$$, đặt $$b = nk$$ ($$k \in \mathbb{N}^*$$), suy ra $$d = mk$$. Khi đó:

$$a + b + c + d = mt + nk + nt + mk = (t + k)(m + n).$$

Vì $$t + k > 1$$ và $$m + n > 1$$ nên $$a + b + c + d$$ là hợp số.

*Áp dụng vào bài toán.* Từ $$2025xy = 2026zt$$, bình phương hai vế được $$(2025x^2)(2025y^2) = (2026z^2)(2026t^2)$$. Theo bổ đề trên, tổng

$$S = 2025x^2 + 2025y^2 + 2026z^2 + 2026t^2$$

là **hợp số**. (Có thể thay $$2025, 2026$$ bởi hai số nguyên dương tùy ý.)

*Người phụ trách:* Nguyễn Việt Hải.

## Bài T2/575

**Đề bài.** Tìm tất cả cặp số nguyên tố $$(p, q)$$ sao cho $$(p^2 + 1) \;\vdots\; q$$ (1) và $$(2^q + 1) \;\vdots\; p$$ (2).

**Lời giải.** Dùng bổ đề về cấp số nguyên: nếu $$h$$ là số nguyên dương nhỏ nhất sao cho $$a^h \equiv 1 \pmod m$$ và $$a^n \equiv 1 \pmod m$$ thì $$h \mid n$$.

Từ (2) suy ra $$p$$ là số nguyên tố lẻ, theo định lý Fermat nhỏ $$2^{p-1} \equiv 1 \pmod p$$ (3). Mặt khác $$2^{2q} - 1 = (2^q - 1)(2^q + 1) \equiv 0 \pmod p$$, nên $$2^{2q} \equiv 1 \pmod p$$ (4). Gọi $$d = \operatorname{ord}_p(2)$$ (5), ta có $$d \mid 2q$$, nên $$d \in \{1; 2; q; 2q\}$$. Do $$p \ge 3$$ nên $$d \ne 1$$, và từ (2) có $$2^q \equiv -1 \not\equiv 1 \pmod p$$ nên $$d \ne q$$.

- Nếu $$d = 2$$: $$2^2 \equiv 1 \pmod p \Rightarrow p = 3$$. Thay vào (1) được $$10 \;\vdots\; q \Rightarrow q \in \{2; 5\}$$. Thử lại chỉ có $$(p, q) = (3, 5)$$ thỏa mãn.
- Nếu $$d = 2q$$: từ (3) suy ra $$2q \mid (p - 1)$$, nên $$q \mid (p - 1)$$. Kết hợp (1) có $$q \mid (p^2 + 1) = (p - 1)(p + 1) + 2 \Rightarrow q \mid 2 \Rightarrow q = 2$$. Thay vào (2) suy ra $$5 \;\vdots\; p \Rightarrow p = 5$$. Thử lại $$(5, 2)$$ thỏa mãn.

Vậy các cặp số nguyên tố cần tìm là $$(3, 5)$$ và $$(5, 2)$$.

*Người phụ trách:* Trần Thị Kim Thanh. *(Tuyên dương bạn Trương Khánh Chi – Vĩnh Phúc.)*

## Bài T3/575

**Đề bài.** Cho số nguyên dương $$n > 1$$ và số nguyên tố $$p$$ thỏa mãn $$n \mid (p - 1)$$ và $$p \mid (n^3 - 1)$$. Chứng minh $$4p - 3$$ là số chính phương.

**Lời giải.** Do $$p - 1 > 0$$ và $$n \mid (p - 1)$$ nên $$p \ge n + 1$$ (1).

Vì $$n^3 - 1 = (n - 1)(n^2 + n + 1) \;\vdots\; p$$ mà $$0 < n - 1 < p$$, suy ra $$p \mid (n^2 + n + 1)$$. Đặt $$n^2 + n + 1 = kp$$ ($$k \in \mathbb{N}^*$$). Nếu $$k \ge 2$$, ta có:

$$k - 1 = (kp - 1) - k(p - 1) = (n^2 + n) - k(p - 1) \;\vdots\; n \Rightarrow k - 1 \ge n \Rightarrow k \ge n + 1 \quad (2).$$

Từ (1) và (2) suy ra $$n^2 + n + 1 = kp \ge (n + 1)^2 = n^2 + 2n + 1 \Rightarrow n \le 0$$ (vô lí). Do đó $$k = 1$$, tức là $$p = n^2 + n + 1$$. Suy ra $$4p - 3 = 4n^2 + 4n + 1 = (2n + 1)^2$$ là số chính phương.

*Người phụ trách:* Nguyễn Anh Dũng. *(Nhiều bạn đọc từ Vĩnh Phúc, Phú Thọ, Hà Nội, Nghệ An, Hải Phòng, Thanh Hóa, Hà Nam có lời giải tốt.)*

## Bài T4/575

**Đề bài.** Cho ngũ giác $$ABCDE$$. Gọi $$M, N, P, Q, K$$ lần lượt là trung điểm của các đường chéo $$AC, BD, CE, DA, EB$$; gọi $$A_1, B_1, C_1, D_1, E_1$$ lần lượt là trung điểm của $$NP, PQ, QK, KM, MN$$. Tính tỉ số diện tích $$\frac{S_{A_1 B_1 C_1 D_1 E_1}}{S_{ABCDE}}$$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art07-fig01.svg' | relative_url }}" alt="Hình vẽ Bài T4/575 — Ngũ giác ABCDE và ngũ giác trung điểm A1B1C1D1E1">
</figure>

Gọi $$O = AA_1 \cap BB_1$$. Áp dụng tính chất đường trung bình cho $$\triangle NPQ$$ và $$\triangle ABD$$, ta có $$A_1 B_1 \parallel NQ \parallel AB$$ và $$\frac{A_1 B_1}{AB} = \frac{1}{4}$$. Suy ra $$\frac{OA_1}{OA} = \frac{OB_1}{OB} = \frac{1}{4}$$.

Tương tự, giao điểm $$O_1 = AA_1 \cap CC_1$$ cũng chia $$AA_1$$ theo tỉ số $$\frac{1}{4}$$, nên $$O_1 \equiv O$$. Lặp lại với $$DD_1, EE_1$$ ta suy ra năm đường thẳng $$AA_1, BB_1, CC_1, DD_1, EE_1$$ đồng quy tại $$O$$.

Hơn nữa:

$$\frac{S_{OA_1 B_1}}{S_{OAB}} = \frac{S_{OB_1 C_1}}{S_{OBC}} = \frac{S_{OC_1 D_1}}{S_{OCD}} = \frac{S_{OD_1 E_1}}{S_{ODE}} = \frac{S_{OE_1 A_1}}{S_{OEA}} = \frac{1}{16}.$$

Theo tính chất dãy tỉ số bằng nhau, ta được $$\frac{S_{A_1 B_1 C_1 D_1 E_1}}{S_{ABCDE}} = \frac{1}{16}$$.

*Người phụ trách:* Nguyễn Thanh Hồng. *(Ba bạn đọc ở Nghệ An và Hà Nội giải đúng.)*

## Bài T5/575

**Đề bài.** Chứng minh $$\frac{1}{\sqrt[3]{1}} + \frac{1}{\sqrt[3]{2}} + \frac{1}{\sqrt[3]{3}} + \cdots + \frac{1}{\sqrt[3]{999}} > 147$$ và nêu bài toán tổng quát.

**Lời giải.** Áp dụng bất đẳng thức AM–GM cho ba số dương $$n, n + 1, n + 1$$ ($$n \in \mathbb{N}^*$$):

$$n + (n + 1) + (n + 1) > 3\sqrt[3]{n(n + 1)^2} \Leftrightarrow 2 > 3\sqrt[3]{n}\left(\sqrt[3]{(n + 1)^2} - \sqrt[3]{n^2}\right) \Leftrightarrow \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{(n + 1)^2} - \sqrt[3]{n^2}\right).$$

Cộng vế theo vế với $$n = 1, 2, \ldots, 999$$, ta thu được:

$$\sum_{n=1}^{999} \frac{1}{\sqrt[3]{n}} > \frac{3}{2}\left(\sqrt[3]{1000^2} - \sqrt[3]{1}\right) = \frac{3}{2} \cdot 99 = 148,5 > 147.$$

*Bài toán tổng quát:* Với mọi $$n \in \mathbb{N}^*$$, $$\sum_{k=1}^n \frac{1}{\sqrt[3]{k}} > \frac{3}{2}\left(\sqrt[3]{(n + 1)^2} - 1\right)$$.

*Người phụ trách:* Phạm Thị Bạch Ngọc.

## Bài T6/575

**Đề bài.** Cho hàm số $$f: \mathbb{N}^* \to \mathbb{N}^*$$ thỏa mãn: (i) $$f(xy) = f(x)f(y)$$ với mọi $$x, y$$ nguyên tố cùng nhau; (ii) $$f(x + y) = f(x) + f(y)$$ với mọi số nguyên tố $$x, y$$. Tính $$f(2021)$$.

**Lời giải.** Ta có $$2021 = 43 \cdot 47$$ nên $$f(2021) = f(43)f(47)$$.

Từ (i) và (ii): $$f(6) = f(2)f(3)$$ và $$f(6) = f(3 + 3) = 2f(3) \Rightarrow f(2) = 2$$. Tiếp tục tính tuần tự:
- $$f(4) = f(2) + f(2) = 4$$; $$f(5) = 2 + f(3)$$; $$f(7) = 4 + f(3)$$;
- $$f(12) = f(5) + f(7) = 6 + 2f(3)$$ và $$f(12) = f(3)f(4) = 4f(3) \Rightarrow f(3) = 3$$.
- Suy ra $$f(5) = 5, f(6) = 6, f(7) = 7$$.
- $$f(21) = f(3)f(7) = 21$$; $$f(19) = f(21) - f(2) = 19$$; $$f(22) = f(3) + f(19) = 22 \Rightarrow f(11) = \frac{f(22)}{2} = 11$$.
- $$f(13) = f(2) + f(11) = 13$$; $$f(44) = f(4)f(11) = 44$$; $$f(41) = f(44) - f(3) = 41$$; $$f(43) = f(41) + f(2) = 43$$.
- $$f(52) = f(4)f(13) = 52$$; $$f(47) = f(52) - f(5) = 47$$.

Vậy $$f(2021) = 43 \cdot 47 = 2021$$.

*Người phụ trách:* Trần Hữu Nam. *(Nhiều bạn đọc trên cả nước có lời giải đúng.)*

## Bài T7/575

**Đề bài.** Cho $$a, b, c$$ là ba cạnh của một tam giác nhọn có một góc khác $$60^\circ$$. Chứng minh $$T = \frac{a^4 + b^4 + c^4}{a^2 b^2 + b^2 c^2 + c^2 a^2}$$ không là số nguyên.

**Lời giải.** Ta có hằng đẳng thức:

$$2(a^2 b^2 + b^2 c^2 + c^2 a^2) - (a^4 + b^4 + c^4) = (a + b + c)(a + b - c)(b + c - a)(c + a - b) = 16S^2 > 0.$$

Suy ra $$a^4 + b^4 + c^4 < 2(a^2 b^2 + b^2 c^2 + c^2 a^2)$$, tức là $$T < 2$$.

Mặt khác $$a^4 + b^4 \ge 2a^2 b^2$$, tương tự cho hai cặp còn lại, cộng lại được $$a^4 + b^4 + c^4 \ge a^2 b^2 + b^2 c^2 + c^2 a^2 \Rightarrow T \ge 1$$. Dấu bằng xảy ra khi $$a = b = c$$ (tam giác đều), trái giả thiết có một góc khác $$60^\circ$$. Do đó $$1 < T < 2$$, nên $$T$$ không phải là số nguyên.

*Người phụ trách:* Tạ Duy Phượng. *(Ghi nhận mở rộng của các bạn đọc.)*

## Bài T8/575

**Đề bài.** Cho hình bình hành $$OEMF$$ có $$\widehat{O} = 60^\circ$$, $$OE = 18$$, $$OF = 2$$. Đường thẳng $$d$$ qua $$M$$ cắt tia $$OE, OF$$ tại $$A, B$$. Tìm giá trị nhỏ nhất của $$AB$$.

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art07-fig02.svg' | relative_url }}" alt="Hình vẽ Bài T8/575 — Hình bình hành OEMF và cát tuyến d qua M">
</figure>

Đặt $$BF = x$$, $$AE = y$$ ($$x, y > 0$$). Do $$\triangle BFM \backsim \triangle MEA$$ (g.g), ta có $$xy = AE \cdot BF = ME \cdot MF = 2 \cdot 18 = 36$$. Theo AM–GM, $$x + 4y \ge 2\sqrt{4xy} = 24$$.

Áp dụng định lý côsin trong $$\triangle OAB$$ với $$\cos 60^\circ = \frac{1}{2}$$:

$$\begin{aligned}
AB^2 &= OA^2 + OB^2 - OA \cdot OB = (y + 18)^2 + (x + 2)^2 - (x + 2)(y + 18) \\
&= x^2 - 14x + y^2 + 34y + 256 = (x - 12)^2 + (y - 3)^2 + 10(x + 4y) + 103 \\
&\ge 10 \cdot 24 + 103 = 343.
\end{aligned}$$

Suy ra $$AB \ge 7\sqrt{7}$$. Đẳng thức xảy ra khi $$x = 12, y = 3$$, tức $$OA = 21, OB = 14$$.

*Người phụ trách:* Nguyễn Văn Linh.

## Bài T9/575

**Đề bài.** Cho $$a, b, c > 0$$ thỏa mãn $$a + b + c = 3$$. Chứng minh:

$$2\sqrt{a^2 b + b^2 c + c^2 a} + 2\sqrt{ab^2 + bc^2 + ca^2} \ge 3\sqrt{ab + bc + ca} + \sqrt{a^2 b^2 + b^2 c^2 + c^2 a^2}.$$

**Lời giải.** *(Theo ý tưởng của Vương Khánh Toàn – Quảng Bình.)*

Bình phương hai vế, bất đẳng thức tương đương với:

$$\begin{aligned}
&4\sum_{\text{cyc}} ab(a + b) + 8\sqrt{(a^2 b + b^2 c + c^2 a)(ab^2 + bc^2 + ca^2)} \\
&\ge 9(ab + bc + ca) + (a^2 b^2 + b^2 c^2 + c^2 a^2) + 6\sqrt{(ab + bc + ca)(a^2 b^2 + b^2 c^2 + c^2 a^2)}.
\end{aligned}$$

Nhờ bất đẳng thức Schur, ta có:

$$\begin{aligned}
(a^2 b + b^2 c + c^2 a)(ab^2 + bc^2 + ca^2) &= a^3 b^3 + b^3 c^3 + c^3 a^3 + abc(a^3 + b^3 + c^3 + 3abc) \\
&\ge a^3 b^3 + b^3 c^3 + c^3 a^3 + abc\sum_{\text{cyc}} ab(a + b) \\
&= (ab + bc + ca)(a^2 b^2 + b^2 c^2 + c^2 a^2).
\end{aligned}$$

Do đó chỉ cần chứng minh:

$$4\sum_{\text{cyc}} ab(a + b) + 2\sqrt{(ab + bc + ca)(a^2 b^2 + b^2 c^2 + c^2 a^2)} \ge 9(ab + bc + ca) + (a^2 b^2 + b^2 c^2 + c^2 a^2).$$

Đặt $$q = ab + bc + ca$$ và $$r = abc$$. Ta có $$\sum_{\text{cyc}} ab(a + b) = 3q - 3r$$, $$a^2 b^2 + b^2 c^2 + c^2 a^2 = q^2 - 6r$$, và theo AM–GM:

$$2\sqrt{(ab + bc + ca)(a^2 b^2 + b^2 c^2 + c^2 a^2)} \ge 2\sqrt{3\sqrt[3]{a^2 b^2 c^2} \cdot 3\sqrt[3]{a^4 b^4 c^4}} = 6r.$$

Vậy chỉ cần $$4(3q - 3r) + 6r \ge 9q + (q^2 - 6r) \Leftrightarrow 3q \ge q^2$$, luôn đúng vì $$q \le \frac{(a + b + c)^2}{3} = 3$$.

*Người phụ trách:* Hoàng Ngọc Minh.

## Bài T10/575

**Đề bài.** Cho hai số nguyên dương $$m, n$$ và các số thực $$a_1, \ldots, a_m$$; $$b_1, \ldots, b_n$$ thỏa mãn $$\sum_{i=1}^m [a_i + q] = \sum_{j=1}^n [b_j + q]$$ với mọi $$q \in [0; 1)$$. Chứng minh $$\sum_{i=1}^m a_i = \sum_{j=1}^n b_j$$.

**Lời giải.** *(Theo Lê Vũ Quỳnh Như – Nghệ An.)*

Lấy tích phân hai vế trên $$[0; 1]$$ theo biến $$q$$:

$$\sum_{i=1}^m \int_0^1 [a_i + q]\,dq = \sum_{j=1}^n \int_0^1 [b_j + q]\,dq.$$

Với mọi số thực $$u$$, đặt $$\{u\} = u - [u] \in [0; 1)$$. Khi $$q \in [0; 1 - \{u\})$$ thì $$[u + q] = [u]$$, còn khi $$q \in [1 - \{u\}; 1)$$ thì $$[u + q] = [u] + 1$$. Do đó:

$$\int_0^1 [u + q]\,dq = [u](1 - \{u\}) + ([u] + 1)\{u\} = [u] + \{u\} = u.$$

Áp dụng cho từng số hạng suy ra $$\sum_{i=1}^m a_i = \sum_{j=1}^n b_j$$.

*Người phụ trách:* Đặng Hùng Thắng.

## Bài T11/575

**Đề bài.** Cho dãy $$(x_n)$$ xác định bởi $$x_1 = 3$$, $$x_{n+1} = x_n^2 - 2$$ ($$\forall n \in \mathbb{N}^*$$). Đặt $$y_n = \sum_{k=1}^n \frac{1}{x_1 x_2 \cdots x_k}$$. Tìm $$\lim_{n \to \infty} y_n$$.

**Lời giải.** Dễ thấy $$(x_n)$$ dương, tăng nghiêm ngặt và $$\lim_{n \to \infty} x_n = +\infty$$. Ta có $$x_n^2 - 4 = (x_{n-1}^2 - 2)^2 - 4 = x_{n-1}^2(x_{n-1}^2 - 4)$$, nên bằng quy nạp:

$$x_n^2 - 4 = 5 x_1^2 x_2^2 \cdots x_{n-1}^2 \Rightarrow \frac{x_n}{x_1 x_2 \cdots x_{n-1}} = \frac{x_n \sqrt{5}}{\sqrt{x_n^2 - 4}} \xrightarrow{n \to \infty} \sqrt{5}.$$

Với mọi $$k \ge 2$$, ta phân tích sai phân:

$$\frac{1}{x_1 x_2 \cdots x_k} = \frac{1}{2}\cdot\frac{x_k^2 - x_{k+1}}{x_1 x_2 \cdots x_k} = \frac{1}{2}\left(\frac{x_k}{x_1 \cdots x_{k-1}} - \frac{x_{k+1}}{x_1 \cdots x_k}\right).$$

Cộng từ $$k = 2$$ đến $$n$$ rồi cho $$n \to +\infty$$, ta được:

$$\lim_{n \to \infty} y_n = \frac{1}{x_1} + \frac{1}{2}\left(\frac{x_2}{x_1} - \sqrt{5}\right) = \frac{1}{3} + \frac{1}{2}\left(\frac{7}{3} - \sqrt{5}\right) = \frac{3 - \sqrt{5}}{2}.$$

*Người phụ trách:* Nguyễn Văn Mậu.

## Bài T12/575

**Đề bài.** Cho hai đường tròn $$(O_1)$$ và $$(O_2)$$ tiếp xúc ngoài nhau, tiếp tuyến chung ngoài $$d$$. Đường tròn $$(O_3)$$ tiếp xúc ngoài $$(O_1), (O_2)$$ và tiếp xúc $$d$$. Gọi $$B_3, B_1, B_2$$ lần lượt là tiếp điểm của $$(O_1)$$ với $$(O_2)$$, $$(O_2)$$ với $$(O_3)$$, $$(O_3)$$ với $$(O_1)$$; $$A_1, A_2, A_3$$ lần lượt là tiếp điểm của $$(O_1), (O_2), (O_3)$$ với $$d$$. Chứng minh $$A_1 B_1, A_2 B_2, A_3 B_3$$ đồng quy.

**Lời giải 1.** *(Theo Lương Xuân Nghĩa – Gia Lai.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art07-fig03.svg' | relative_url }}" alt="Hình 1 — Bài T12/575: Ba đường tròn đôi một tiếp xúc ngoài và tiếp tuyến chung d">
  <figcaption>Hình 1</figcaption>
</figure>

Dùng bổ đề quen thuộc: hai đường tròn tiếp xúc ngoài tại $$T$$ và cùng tiếp xúc $$d$$ tại $$A_1, A_2$$ thì $$\widehat{A_1 T A_2} = 90^\circ$$.

Gọi $$E, F$$ là giao điểm thứ hai của $$A_3 B_1$$ với $$(O_2)$$ và $$A_3 B_2$$ với $$(O_1)$$; $$D = A_1 A_2 \cap B_1 B_2$$. Từ bổ đề trên, $$\widehat{A_3 B_1 A_2} = \widehat{A_3 B_2 A_1} = \widehat{A_1 B_3 A_2} = 90^\circ$$, suy ra $$(A_2, O_2, E)$$, $$(A_1, O_1, F)$$, $$(A_1, B_3, E)$$ và $$(A_2, B_3, F)$$ thẳng hàng.

Bằng hệ thức lượng trong tam giác vuông, $$\mathcal{P}_{F/(O_2)} = \overline{FA_2} \cdot \overline{FB_3} = FA_1^2 = \overline{FA_3} \cdot \overline{FB_2} = \mathcal{P}_{F/(O_3)}$$, và tương tự $$\mathcal{P}_{E/(O_1)} = \mathcal{P}_{E/(O_3)}$$. Vậy $$FB_1$$ là tiếp tuyến chung của $$(O_2), (O_3)$$ và $$EB_2$$ là tiếp tuyến chung của $$(O_1), (O_3)$$. Áp dụng định lý Pascal cho sáu điểm $$\binom{B_1 A_3 B_2}{A_3 B_2 B_1}$$ suy ra $$D, E, F$$ thẳng hàng. Theo định lý Desargues cho $$\triangle B_1 B_2 A_3$$ và $$\triangle A_1 A_2 B_3$$, ba đường thẳng $$A_1 B_1, A_2 B_2, A_3 B_3$$ đồng quy.

**Lời giải 2 (Nghịch đảo).**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/579/figures/art07-fig04.svg' | relative_url }}" alt="Hình 2 — Bài T12/575: Ảnh qua phép nghịch đảo tâm A3">
  <figcaption>Hình 2</figcaption>
</figure>

Xét phép nghịch đảo $$N_{A_3}^{R^2}$$: đường thẳng $$d$$ bất biến; $$(O_1), (O_2)$$ biến thành hai đường tròn $$(K_1), (K_2)$$; $$(O_3)$$ biến thành đường thẳng $$(K_3) \parallel d$$; $$A_1, A_2 \mapsto X_1, X_2$$; $$B_1, B_2, B_3 \mapsto Y_1, Y_2, Y_3$$; hai đường thẳng $$A_1 B_1, A_2 B_2$$ biến thành hai đường tròn $$(A_3 X_1 Y_1), (A_3 X_2 Y_2)$$; đường thẳng $$A_3 B_3$$ biến thành $$A_3 Y_3$$.

Gọi $$S$$ là giao điểm thứ hai của $$(A_3 X_1 Y_1)$$ và $$(A_3 X_2 Y_2)$$. Dễ thấy $$X_1 X_2 Y_1 Y_2$$ là hình vuông tâm $$Y_3$$, do đó $$\overline{Y_3 X_1} \cdot \overline{Y_3 Y_1} = \overline{Y_3 X_2} \cdot \overline{Y_3 Y_2}$$, suy ra $$Y_3$$ thuộc trục đẳng phương $$A_3 S$$. Vậy $$A_3, Y_3, S$$ thẳng hàng, tức $$A_1 B_1, A_2 B_2, A_3 B_3$$ đồng quy tại nghịch ảnh của $$S$$.

*Người phụ trách:* Nguyễn Minh Hà.

## Bài L1/575

**Đề bài.** Một thùng kín cao $$h = 3\text{ m}$$ chứa đầy nước. Ở đáy thùng có hai bọt không khí thể tích bằng nhau, áp suất ở đáy là $$p_0 = 150\text{ kPa}$$. Tính áp suất ở đáy khi: (a) cả hai bọt nổi sát nắp; (b) một bọt nổi sát nắp, một bọt ở sát đáy.

**Lời giải.** Gọi $$V$$ là thể tích ban đầu mỗi bọt, $$p = \rho g h = 1 \cdot 9,81 \cdot 3 \approx 29,5\text{ kPa}$$.

a) Thùng kín nên tổng thể tích khí không đổi, áp suất trong mỗi bọt giữ nguyên $$p_0$$, suy ra áp suất ở đáy là:

$$p_2 = p_0 + \rho g h = 150 + 29,5 = 179,5\text{ kPa}.$$

b) Gọi $$V', V''$$ là thể tích bọt ở sát nắp và sát đáy. Ta có $$V' + V'' = 2V$$ và theo định luật Boyle: $$p_0 V = p_1 V''$$ và $$p_0 V = (p_1 - p) V'$$. Khử $$V', V''$$ được phương trình:

$$p_1^2 - (p_0 + p)p_1 + \frac{1}{2} p_0 p = 0 \Rightarrow p_1 = \frac{1}{2}\left(p_0 + p + \sqrt{p_0^2 + p^2}\right) \approx 166\text{ kPa}$$

(chọn nghiệm thỏa mãn $$p_1 > p$$).

*Người phụ trách:* Nguyễn Xuân Quang.

## Bài L2/575

**Đề bài.** Một mẫu phóng xạ phát ra $$220\,000$$ hạt $$\alpha$$ trong ngày đầu tiên ($$t_1 = 1\text{ ngày}$$) và $$400\,000$$ hạt $$\alpha$$ trong hai ngày kế tiếp ($$t_2 = 2t_1$$). Biết hạt nhân con bền, tính chu kì bán rã $$T$$.

**Lời giải.** Số hạt $$\alpha$$ phát ra trong hai khoảng thời gian lần lượt là $$N_{\alpha_1} = N_0\left(1 - 2^{-t_1/T}\right)$$ và $$N_{\alpha_2} = N_0 \cdot 2^{-t_1/T}\left(1 - 2^{-2t_1/T}\right)$$. Chia hai vế:

$$\frac{400\,000}{220\,000} = \frac{N_{\alpha_2}}{N_{\alpha_1}} = 2^{-t_1/T}\left(1 + 2^{-t_1/T}\right) = 2^{-t_1/T} + 2^{-2t_1/T}.$$

Đặt $$u = 2^{-t_1/T} \in (0, 1)$$, ta có $$u^2 + u - \frac{20}{11} = 0$$, hay $$2^{t_1/T} = \frac{11}{40}\left(1 + \sqrt{\frac{91}{11}}\right)$$ theo biến đổi tương đương, cho $$T = \frac{t_1 \ln 2}{-\ln u} \approx 11\text{ ngày}$$.

*Người phụ trách:* Đinh Thị Thái Quỳnh.
