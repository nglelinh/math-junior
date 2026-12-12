---
layout: thtt_article
title: "Sử dụng nguyên lí Dirichlet để chứng minh bất đẳng thức"
slug: "10-su-dung-nguyen-li-dirichlet-de-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Trần Minh Vương (SV lớp Y3B, ĐH Y Hà Nội) & Nguyễn Văn Quý (SV K56, ĐHKHTN, ĐHQG Hà Nội)"
issue: 447
month: "09"
year: 2014
magazine_pages: "28–31"
pages: "28–31"
lang: vi
permalink: /thtt/447/10-su-dung-nguyen-li-dirichlet-de-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Phương pháp giải toán">
</figure>

Trong toán học, nguyên lí Dirichlet có rất nhiều ứng dụng. Nhiều kết quả sâu sắc của Toán học, đặc biệt là trong *Tổ hợp* và *Toán rời rạc* có thể chứng minh dựa trên nguyên lí Dirichlet. Bài viết này xin giới thiệu với các bạn một ứng dụng khá thú vị của nguyên lí Dirichlet trong các bài toán chứng minh bất đẳng thức (BĐT).

Ở dạng đơn giản nhất, nguyên lí Dirichlet được phát biểu như sau:

*Nếu nhốt $n + 1$ ($n \in \mathbb{N}$) con Thỏ vào $n$ cái chuồng thì luôn có ít nhất hai con Thỏ bị nhốt trong một cái chuồng.*

Sử dụng nguyên lí Dirichlet, ta có: trong ba số thực $x, y, z$ luôn tồn tại hai số có tích dương (cùng dấu) hoặc tích bằng $0$, không mất tính tổng quát giả sử hai số đó là $y, z$, khi đó $yz \ge 0$. Bây giờ sử dụng ý tưởng này chúng ta giải quyết các bài toán sau.

## Các bài toán áp dụng

**Bài toán 1.** *Cho các số thực $a, b, c$. Chứng minh rằng $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 3(a + b + c)^2$.*

**Lời giải.** Theo nguyên lí Dirichlet, trong ba số $a^2 - 1, b^2 - 1, c^2 - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b^2 - 1)(c^2 - 1) \ge 0$. Khi đó:

$$(b^2 + 2)(c^2 + 2) = 3(b^2 + c^2 + 1) + (b^2 - 1)(c^2 - 1) \ge 3(b^2 + c^2 + 1).$$

Như vậy ta chỉ cần chứng minh $(a^2 + 2)(b^2 + c^2 + 1) \ge (a + b + c)^2$. BĐT này hiển nhiên đúng vì theo BĐT Bunyakovsky thì

$$(a^2 + 1 + 1)(1 + b^2 + c^2) \ge (a + b + c)^2.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$ hoặc $a = b = c = -1$.

*Nhận xét.* Do $(a + b + c)^2 \ge 3(ab + bc + ca)$ nên từ kết quả trên ta thu được bài toán sau trong đề thi APMO 2004: $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$.

---

**Bài toán 2.** *Cho các số thực $a, b, c$ thỏa mãn $ab + bc + ca = abc + 2$. Chứng minh rằng:*
i) $a^2 + b^2 + c^2 + abc \ge 4$.
ii) $a^2 + b^2 + c^2 + abc(a + b + c - 2) \ge 4$.

**Lời giải.** Theo nguyên lí Dirichlet, trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b - 1)(c - 1) \ge 0$, suy ra $b + c \le 1 + bc$. Do đó:

$$abc + 2 = bc + a(b + c) \le bc + a(bc + 1) \quad \text{hay} \quad a + bc \ge 2.$$

i) Sử dụng BĐT Cauchy và $a + bc \ge 2$, ta có

$$a^2 + b^2 + c^2 + abc - 4 \ge a^2 + 2bc + abc - 4 = (a + 2)(a + bc - 2) \ge 0.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

ii) Sử dụng BĐT Cauchy và $1 + bc \ge b + c$, $a + bc \ge 2$, ta có

$$\begin{aligned} a^2 + b^2 + c^2 + abc(a + b + c - 2) &= a^2(1 + bc) + abc(b + c) + b^2 + c^2 - 2abc \\ &\ge a^2(b + c) + abc(b + c) + 2bc - 2abc \\ &= a(b + c)(a + bc) + 2bc - 2abc \\ &\ge 2a(b + c) + 2bc - 2abc = 4. \end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

---

**Bài toán 3.** *Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng:*
i) $a^2 + b^2 + c^2 + (a + b + c)^2 \le 12$.
ii) $\dfrac{1}{2a^2 + 1} + \dfrac{1}{2b^2 + 1} + \dfrac{1}{2c^2 + 1} + \dfrac{2(a + b + c)^2}{3} \le 7$.

**Lời giải.**
i) Do $a^2 + b^2 + c^2 + abc = 4$ nên BĐT cần chứng minh tương đương với

$$2(4 - abc) + 2(ab + bc + ca) \le 12 \Leftrightarrow ab + bc + ca - abc \le 2.$$

Từ giả thiết ta cũng có $a, b, c \in (0; 2)$. Do đó

$$4 = a^2 + b^2 + c^2 + abc \ge a^2 + 2bc + abc \Leftrightarrow (2 - a)(2 - a - bc) \ge 0 \Rightarrow 2 \ge a + bc.$$

Theo nguyên lí Dirichlet, trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b - 1)(c - 1) \ge 0$, suy ra $b + c \le 1 + bc$. Vậy

$$ab + bc + ca - abc = bc + a(b + c) - abc \le bc + a(1 + bc) - abc = bc + a \le 2.$$

ii) Do $\dfrac{1}{2a^2 + 1} = 1 - \dfrac{2a^2}{2a^2 + 1}$ nên ta có thể viết BĐT cần chứng minh dưới dạng

$$4 + \frac{2a^2}{2a^2 + 1} + \frac{2b^2}{2b^2 + 1} + \frac{2c^2}{2c^2 + 1} \ge \frac{2(a + b + c)^2}{3}.$$

Đặt $(a + b + c)^2 = x$, ta có $a^2 + b^2 + c^2 \le 12 - x$. Sử dụng BĐT Schwarz, ta có

$$\frac{a^2}{2a^2 + 1} + \frac{b^2}{2b^2 + 1} + \frac{c^2}{2c^2 + 1} \ge \frac{(a + b + c)^2}{2(a^2 + b^2 + c^2) + 3} \ge \frac{x}{27 - 2x}.$$

Ta chỉ cần chứng minh

$$4 + \frac{2x}{27 - 2x} \ge \frac{2x}{3} \Leftrightarrow \frac{4(x - 9)^2}{3(27 - 2x)} \ge 0.$$

BĐT cuối hiển nhiên đúng. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

---

**Bài toán 4.** *(Tập huấn Đội tuyển Việt Nam dự thi IMO 2009)* *Tìm hằng số $k$ nhỏ nhất để bất đẳng thức sau đúng với mọi số thực không âm $a, b, c$:*

$$abc + 2 + k\left[(a - 1)^2 + (b - 1)^2 + (c - 1)^2\right] \ge a + b + c.$$

**Lời giải.**
- Cho $a = 0, b = c = 1 + \dfrac{1}{\sqrt{2}}$, ta có $2 + k\left(1 + \dfrac{1}{2} + \dfrac{1}{2}\right) \ge \sqrt{2} + 2 \Rightarrow k \ge \dfrac{1}{\sqrt{2}}$.
- Ta chứng minh $k = \dfrac{1}{\sqrt{2}}$ thỏa mãn điều kiện bài toán. Thật vậy, theo nguyên lí Dirichlet, trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b - 1)(c - 1) \ge 0$. Sử dụng BĐT Cauchy và BĐT Schwarz ta có

$$(a - 1)^2 + (b - 1)^2 + (c - 1)^2 \ge (a - 1)^2 + \frac{1}{2}(b + c - 2)^2 \ge \sqrt{2}(a - 1)(2 - b - c).$$

Do đó

$$\begin{aligned} abc + 2 + \frac{1}{\sqrt{2}}\left[(a - 1)^2 + (b - 1)^2 + (c - 1)^2\right] &\ge abc + 2 + (a - 1)(2 - b - c) \\ &= a + b + c + abc - ab - ac + a \\ &= a + b + c + a(b - 1)(c - 1) \ge a + b + c \quad (\text{đpcm}). \end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$ hoặc $a = 0, b = c = 1 + \dfrac{1}{\sqrt{2}}$ hoặc các hoán vị. Vậy hằng số $k$ nhỏ nhất cần tìm là $k = \dfrac{1}{\sqrt{2}}$.

*Nhận xét.*
1) Việc chọn $a = 0, b = c = 1 + \dfrac{1}{\sqrt{2}}$ để tìm hằng số $k$ trong lời giải trên không phải một cách tình cờ. Do BĐT trên là BĐT đối xứng ba biến nên có $2$ trường hợp đáng chú ý về dấu bằng là *ba biến bằng nhau* hoặc *có biến nhận giá trị tại biên*. Trong trường hợp ba biến bằng nhau thì bài toán đúng với mọi $k$. Với trường hợp còn lại, ta giả sử $a = 0$, khi đó BĐT trở thành:

$$2 + k\left[(b - 1)^2 + (c - 1)^2 + 1\right] \ge b + c \Leftrightarrow k\left[(b - 1)^2 + (c - 1)^2 + 1\right] \ge b + c - 2.$$

Ta có $(b - 1)^2 + (c - 1)^2 + 1 \ge \dfrac{1}{2}(b + c - 2)^2 + 1 \ge \sqrt{2}(b + c - 2)$. Từ đây ta thấy $k = \dfrac{1}{\sqrt{2}}$, $b = c = 1 + \dfrac{1}{\sqrt{2}}$.

2) Cho $k = 2$ ta thu được BĐT sau trong cuộc thi HELLO IMO 2007: $abc + 2(a^2 + b^2 + c^2) + 8 \ge 5(a + b + c)$.

---

**Bài toán 5.** *Cho các số thực dương $a, b, c$ thỏa mãn: $a + b + c = 3$. Chứng minh rằng*

$$(a + b + ab)(b + c + bc)(c + a + ca) \ge 27abc.$$

**Lời giải.** Theo nguyên lí Dirichlet, trong ba số $bc - a, ca - b, ab - c$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(ca - b)(ab - c) \ge 0$. Khi đó

$$\begin{aligned} (a + b + ab)(c + a + ca) &= (3 + ab - c)(3 + ac - b) \\ &= 3(3 - b - c + ab + ca) + (ab - c)(ca - b) \\ &\ge 3(3 - b - c + ab + ca) = 3(a + ab + ca). \end{aligned}$$

Do đó ta chỉ cần chứng minh $(a + ab + ca)(b + c + bc) \ge 9abc$. BĐT này hiển nhiên đúng vì theo BĐT Bunyakovsky

$$(a + ab + ca)(bc + c + b) \ge (\sqrt{abc} + \sqrt{abc} + \sqrt{abc})^2 = 9abc.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

Trong các bài toán chứng minh BĐT, thông thường những BĐT ít biến sẽ dễ chứng minh hơn những BĐT nhiều biến. Vì vậy một ý tưởng ta có thể áp dụng là sử dụng nguyên lí Dirichlet để đưa bài toán về ít biến hơn.

---

**Bài toán 6.** *(Middle European Mathematical Olympiad 2009)* *Cho các số thực dương $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng*

$$\sqrt{9 + 16a^2} + \sqrt{9 + 16b^2} + \sqrt{9 + 16c^2} \ge 3 + 4(a + b + c).$$

**Lời giải.** Theo nguyên lí Dirichlet, trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b - 1)(c - 1) \ge 0$, suy ra $b + c \le 1 + bc$. Sử dụng BĐT Minkowski, ta có:

$$\sqrt{9 + 16b^2} + \sqrt{9 + 16c^2} \ge \sqrt{(3 + 3)^2 + (4b + 4c)^2} = \sqrt{36 + 16(b + c)^2}.$$

Như vậy ta chỉ cần chứng minh $\sqrt{9 + 16a^2} + \sqrt{36 + 16(b + c)^2} \ge 3 + 4(a + b + c)$. Để ý rằng

$$\begin{aligned} \sqrt{36 + 16(b + c)^2} - 4(b + c) &= \frac{36}{\sqrt{36 + 16(b + c)^2} + 4(b + c)} \\ &\ge \frac{36}{\sqrt{36 + 16(1 + bc)^2} + 4(1 + bc)} \\ &= \sqrt{36 + 16(1 + bc)^2} - 4(1 + bc) = \sqrt{36 + 16\left(1 + \frac{1}{a}\right)^2} - 4\left(1 + \frac{1}{a}\right). \end{aligned}$$

Ta chứng minh

$$\sqrt{9 + 16a^2} + \sqrt{36 + 16\left(1 + \frac{1}{a}\right)^2} \ge 4a + 7 + \frac{4}{a}.$$

Bình phương hai vế và rút gọn, ta có thể viết BĐT này dưới dạng

$$\sqrt{(9 + 16a^2)\left(13 + \frac{8}{a} + \frac{4}{a^2}\right)} \ge 14a + 5 + \frac{6}{a}$$

$$\Leftrightarrow (9 + 16a^2)\left(13 + \frac{8}{a} + \frac{4}{a^2}\right) \ge \left(14a + 5 + \frac{6}{a}\right)^2$$

$$\Leftrightarrow 12a^2 - 12a - 12 + \frac{12}{a} \ge 0 \Leftrightarrow \frac{12(a - 1)^2(a + 1)}{a} \ge 0.$$

BĐT cuối hiển nhiên đúng. Phép chứng minh hoàn tất. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

---

**Bài toán 7.** *(Romania Team Selection Test 2006)* *Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng*

$$\frac{1}{a^2} + \frac{1}{b^2} + \frac{1}{c^2} \ge a^2 + b^2 + c^2.$$

**Lời giải.** Theo nguyên lí Dirichlet, trong ba số $a - 1, b - 1, c - 1$ luôn tồn tại hai số có tích không âm. Không mất tính tổng quát, giả sử $(b - 1)(c - 1) \ge 0$, suy ra $b + c \le 1 + bc$. Khi đó

$$b^2 + c^2 = (b + c)^2 - 2bc \le (b + c)^2 - 2(b + c - 1) = (3 - a)^2 - 2(2 - a) = a^2 - 4a + 5.$$

Sử dụng BĐT Cauchy, ta có:

$$\frac{1}{b^2} + \frac{1}{c^2} \ge \frac{2}{bc} \ge \frac{8}{(b + c)^2} = \frac{8}{(3 - a)^2}.$$

Như vậy ta chỉ cần chứng minh

$$\frac{1}{a^2} + \frac{8}{(3 - a)^2} \ge 2a^2 - 4a + 5 \Leftrightarrow \frac{9a^2 - 6a + 9}{a^2(3 - a)^2} - 3 \ge 2a^2 - 4a + 2 = 2(a - 1)^2$$

$$\Leftrightarrow \frac{(a - 1)^2(9 + 12a - 3a^2)}{a^2(3 - a)^2} \ge 2(a - 1)^2.$$

Sử dụng BĐT Cauchy, ta có $a(3 - a) \le \dfrac{1}{4}(a + 3 - a)^2 = \dfrac{9}{4}$. Do đó

$$\frac{9 + 12a - 3a^2}{a^2(3 - a)^2} - 2 \ge \frac{4(3 + 4a - a^2)}{3a(3 - a)} - 2 = \frac{2a^2 - 2a + 12}{3a(3 - a)} > 0.$$

Phép chứng minh hoàn tất. Đẳng thức xảy ra khi và chỉ khi $a = b = c = 1$.

## Bài tập

Qua các bài toán trên, chúng ta thấy được phần nào ứng dụng đơn giản nhưng thú vị của nguyên lí Dirichlet trong chứng minh BĐT. Việc kết hợp các BĐT cổ điển và nguyên lí Dirichlet cho chúng ta những lời giải khá đơn giản và ngắn gọn. Cuối cùng mời các bạn vận dụng phương pháp này để làm các bài tập sau:

1. Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng $\dfrac{ab}{c} + \dfrac{bc}{a} + \dfrac{ca}{b} \ge a^2 + b^2 + c^2$.
2. Cho các số thực dương $a, b, c$ thỏa mãn $a + b + c = 3$. Chứng minh rằng $(a^2 - a + 1)(b^2 - b + 1)(c^2 - c + 1) \ge 1$.
3. Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = abc + 2$. Chứng minh rằng

$$\frac{a}{\sqrt{a + 2bc}} + \frac{b}{\sqrt{b + 2ca}} + \frac{c}{\sqrt{c + 2ab}} \le \sqrt{a + b + c}.$$

4. Cho các số thực $a, b, c$ thỏa mãn $abc \ge 0$. Chứng minh rằng $2 + abc + \dfrac{1}{2}(a^2 + b^2 + c^2 - ab - bc - ca) \ge a + b + c$.
5. Cho các số thực dương $a, b, c$ thỏa mãn $ab + bc + ca = abc + 2$. Chứng minh rằng

$$\frac{ab(2 - c)}{a^2 + abc + b^2} + \frac{bc(2 - a)}{b^2 + abc + c^2} + \frac{ca(2 - b)}{c^2 + abc + a^2} \le 1.$$

6. Cho các số thực dương $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = 3$. Chứng minh rằng $(a^2 + b^2 + abc)(b^2 + c^2 + abc)(c^2 + a^2 + abc) \ge 3abc(a + b + c)$.
7. Cho các số thực $a, b, c, d$ thỏa mãn $abcd = 1$. Chứng minh rằng $(a^2 + 1)(b^2 + 1)(c^2 + 1)(d^2 + 1) \ge (a + b + c + d)^2$.
8. *(China Girls Mathematical Olympiad 2011)* Cho các số thực dương $a, b, c, d$ thỏa mãn $abcd = 1$. Chứng minh rằng

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d} + \frac{9}{a + b + c + d} \ge \frac{25}{4}.$$

9. Cho các số thực $a, b, c$ thỏa mãn $abc = 1$. Chứng minh rằng $\sqrt{a^2 - a + 1} + \sqrt{b^2 - b + 1} + \sqrt{c^2 - c + 1} \ge a + b + c$.
