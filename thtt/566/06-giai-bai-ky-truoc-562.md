---
layout: thtt_article
title: "Giải bài kỳ trước (Kỳ 562 — T1–T12, L1–L2)"
slug: "giai-bai-ky-truoc-562"
section: "Giải bài kỳ trước"
author: "Nhiều tác giả"
issue: 566
month: 8
year: 2024
magazine_pages: "22–31"
pages: "22–31"
lang: vi
permalink: /thtt/566/giai-bai-ky-truoc-562/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/photos/sec-giai-bai.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

**Bài T1/562.** *Tìm các số nguyên dương $x, y$ thỏa mãn $(x + y)^4 + y \le 64x$.*

**Lời giải.** Do $x \ge 1$ và $y \ge 1$ nên $64x < 64(x + y)$. Từ đó và giả thiết $(x + y)^4 + y \le 64x$ suy ra:
$$(x + y)^4 < (x + y)^4 + y \le 64x < 64(x + y) \Rightarrow (x + y)^3 < 64 = 4^3 \Rightarrow 2 \le x + y \le 3.$$
- Nếu $x + y = 2$ thì $x = y = 1$ và có $2^4 + 1 < 64$, thỏa mãn.
- Nếu $x + y = 3$ thì $(x; y) = (2; 1)$ ($3^4 + 1 < 128$, thỏa mãn) hoặc $(x; y) = (1; 2)$ ($3^4 + 1 > 64$, không thỏa mãn).

Vậy có hai cặp số nguyên dương $(x; y)$ thỏa mãn là $(1; 1)$ và $(2; 1)$.

*Nhận xét (Nguyễn Việt Hải):* Các bạn có lời giải đúng: Lưu Diệp Chi (Thái Bình); Phạm Nguyễn Nguyệt Linh, Nguyễn Sỹ Bảo Long, Nguyễn Đắc Sang, Nguyễn Thái Dũng, Nguyễn Thị Kim Ngân, Nguyễn Bình (Nghệ An); Lê Bạch Hải Đăng (Cộng hòa Áo).

---

**Bài T2/562.** *Tìm tất cả các số tự nhiên $M$ có $3$ chữ số mà $M^n$ có $3$ chữ số tận cùng là $M$ với mọi số nguyên dương $n$.*

**Lời giải.** *Nhận xét:* Với $a$ và $b$ là hai số nguyên khác nhau thì $a^n - b^n$ chia hết cho $a - b$ với mọi số nguyên dương $n$.

Giả sử $M$ là số có ba chữ số thỏa mãn đề bài. Do $M^n$ có ba chữ số tận cùng là $M$ nên $A_n = M^n - M$ chia hết cho $1000$ với mọi số nguyên dương $n$ (*).
- Với $n = 1$: $A_1 = 0$ (hiển nhiên thỏa mãn (*)).
- Với $n = 2$: $A_2 = M(M - 1) \mathrel{\vdots} 1000 = 2^3 \cdot 5^3$. Vì $(M, M - 1) = 1$ nên chỉ xảy ra hai trường hợp:
  a) $M \mathrel{\vdots} 125$ và $(M - 1) \mathrel{\vdots} 8$. Vì $M \in \{125, 250, 375, 500, 625, 750, 875\}$ nên chỉ có $M = 625$ thỏa mãn $(M - 1) \mathrel{\vdots} 8$.
  b) $M \mathrel{\vdots} 8$ và $(M - 1) \mathrel{\vdots} 125$. Vì $M \in \{126, 251, 376, 501, 626, 751, 876\}$ nên chỉ có $M = 376$ thỏa mãn $M \mathrel{\vdots} 8$.

Kiểm tra với mọi $n \ge 2$:
- Với $M = 625$: $A_n = 625(625^{n-1} - 1)$ có $625 \mathrel{\vdots} 125$ và $(625^{n-1} - 1) \mathrel{\vdots} 624 \mathrel{\vdots} 8 \Rightarrow A_n \mathrel{\vdots} 1000$.
- Với $M = 376$: $A_n = 376(376^{n-1} - 1)$ có $376 \mathrel{\vdots} 8$ và $(376^{n-1} - 1) \mathrel{\vdots} 375 \mathrel{\vdots} 125 \Rightarrow A_n \mathrel{\vdots} 1000$.

Vậy có hai số tự nhiên $376$ và $625$ thỏa mãn đề bài.

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương Nguyễn Trung Hiếu (Phú Thọ) và Lê Bạch Hải Đăng (Cộng hòa Áo) có lời giải chặt chẽ, ngắn gọn.

---

**Bài T3/562.** *Tìm tất cả các cặp số nguyên $(x, y)$ thỏa mãn $(x^2 + 1)(2y^3 + 1) = 2y^2(x^3 + x + 1)$.*

**Lời giải.** Nếu $y = 0$ phương trình trở thành $x^2 + 1 = 0$, vô nghiệm. Với $y \neq 0$, phương trình tương đương với:
$$\frac{x^3 + x + 1}{x^2 + 1} = \frac{2y^3 + 1}{2y^2} \Leftrightarrow x + \frac{1}{x^2 + 1} = y + \frac{1}{2y^2} \Leftrightarrow x - y = \frac{1}{2y^2} - \frac{1}{x^2 + 1}.$$
Vì $x, y \in \mathbb{Z}$ nên $0 < \dfrac{1}{x^2 + 1} \le 1$ và $0 < \dfrac{1}{2y^2} \le \dfrac{1}{2}$, suy ra $0 \le \left|\dfrac{1}{2y^2} - \dfrac{1}{x^2 + 1}\right| < 1$. Do đó:
$$x - y = \frac{1}{2y^2} - \frac{1}{x^2 + 1} = 0 \Leftrightarrow \begin{cases} x = y \\ 2y^2 = x^2 + 1 \end{cases} \Leftrightarrow x = y = \pm 1.$$
Vậy tập nghiệm là $(x; y) \in \{(-1; -1), (1; 1)\}$.

*Nhận xét (Nguyễn Anh Dũng):* Có thể giải bằng tính chia hết: $2y^2 \mathrel{\vdots} (x^2 + 1)$ và $(x^2 + 1) \mathrel{\vdots} 2y^2 \Rightarrow x^2 + 1 = 2y^2 \Rightarrow x = y = \pm 1$. Các bạn có bài giải tốt: Lê Tuấn Hiệp (Hưng Yên), Trần Ngọc Tú (Phú Thọ), Lưu Diệp Chi (Thái Bình), Nguyễn Bình, Nguyễn Tất Hoàng Anh, Hoàng Văn Nhân (Nghệ An), Lê Bạch Hải Đăng (Cộng hòa Áo).

---

**Bài T4/562.** *Qua trung điểm của một cạnh bên của một hình thang, hãy dựng đường thẳng chia hình thang thành hai phần có diện tích bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ Bài T4/562">
</figure>

**Lời giải.** Xét hình thang $ABCD$ với hai đáy $AB < CD$. Gọi $E$ là trung điểm cạnh bên $AD$. Dễ thấy $S_{ABE} < \dfrac{1}{2}S_{ABCD}$ và $S_{CDE} < \dfrac{1}{2}S_{ABCD}$, nên đường thẳng qua $E$ chia đôi diện tích hình thang $ABCD$ cắt cạnh $BC$ tại điểm $F$.

Gọi $H, K$ lần lượt là hình chiếu vuông góc của $F$ trên hai đường thẳng $CD$ và $AB$. Dễ thấy $S_{FEA} = S_{FED}$, suy ra $S_{ABF} = S_{CDF}$. Do đó:
$$\frac{1}{2}AB \cdot FK = \frac{1}{2}CD \cdot FH \Leftrightarrow \frac{FK}{FH} = \frac{CD}{AB}.$$
Lại có theo hệ quả định lí Thales: $\dfrac{FK}{FH} = \dfrac{FB}{FC}$. Suy ra $\dfrac{FB}{FC} = \dfrac{CD}{AB}$. Vậy điểm $F$ là điểm chia đoạn $BC$ theo tỉ số $k = \dfrac{CD}{AB}$.

*Nhận xét (Nguyễn Thanh Hồng):* Chỉ có bạn Hoàng Văn Nhân (8C, THCS Lý Nhật Quang, Đô Lương, Nghệ An) cho lời giải đúng.

---

**Bài T5/562.** *Cho các số thực $a, b, c$ đôi một khác nhau và thỏa mãn $a^2 + b^2 + c^2 = 2$. Tìm giá trị nhỏ nhất của biểu thức*
$$P = \frac{1}{(a - b)^4} + \frac{1}{(b - c)^4} + \frac{1}{(c - a)^4}.$$

**Lời giải.** Không mất tính tổng quát giả sử $a > b > c$, khi đó $a - b > 0, b - c > 0$. Sử dụng bất đẳng thức Cauchy ta có:
$$\frac{1}{(a - b)^4} + \frac{1}{(b - c)^4} \ge \frac{2}{(a - b)^2(b - c)^2} \ge \frac{2}{\left[\left(\dfrac{a - b + b - c}{2}\right)^2\right]^2} = \frac{32}{(a - c)^4}.$$
Do đó $P \ge \dfrac{33}{(a - c)^4}$. Để ý rằng $(a + c)^2 \ge 0 \Leftrightarrow (a - c)^2 \le 2(a^2 + c^2) \le 2(a^2 + b^2 + c^2) = 4 \Rightarrow (a - c)^4 \le 16 \Rightarrow P \ge \dfrac{33}{16}$.

Đẳng thức xảy ra khi $(a; b; c) = (1; 0; -1)$ và các hoán vị. Vậy giá trị nhỏ nhất của $P$ là $\dfrac{33}{16}$.

*Nhận xét (Hồ Hải):* Các bạn có lời giải tốt: Lê Tuấn Hiệp (Hưng Yên), Lưu Diệp Chi (Thái Bình), Nguyễn Văn Đức Thắng (Nghệ An), Nguyễn Chánh Thiện (TP. Hồ Chí Minh).

---

**Bài T6/562.** *Cho $a, b, c$ là các số không âm thỏa mãn $a^2 + b^2 + c^2 = 2$. Chứng minh rằng*
$$a^3(1 + bc) + b^3(1 + ca) + c^3(1 + ab) \le 2\sqrt{2} \quad (1).$$

**Lời giải.**
*Cách 1.* Ta có $(1) \Leftrightarrow a^3 + b^3 + c^3 + 2abc \le 2\sqrt{2}$ (2).
Áp dụng BĐT Cauchy: $a^2b^2 + a^2c^2 \ge 2a^2bc$, $a^2b^2 + b^2c^2 \ge 2b^2ac \Rightarrow 2a^2b^2 + c^2(a^2 + b^2) \ge 2abc(a + b)$ (3).
Áp dụng BĐT Bunyakovsky:
$$P = (a^3 + b^3 + c^3 + 2abc)^2 = [a(a^2 + bc) + b(b^2 + ac) + c \cdot c^2]^2$$
$$\le (a^2 + b^2 + c^2)\left[(a^2 + bc)^2 + (b^2 + ac)^2 + c^4\right]$$
$$= (a^2 + b^2 + c^2)\left[(a^2 + b^2 + c^2)^2 + 2abc(a + b) - c^2(a^2 + b^2) - 2a^2b^2\right] \le (a^2 + b^2 + c^2)^3 = 8.$$
Do đó (2) đúng. Dấu "=" xảy ra khi $(a; b; c) = (\sqrt{2}; 0; 0)$ và các hoán vị.

*Cách 2.* Bình phương hai vế và đồng bậc hóa với $(a^2 + b^2 + c^2)^3 = 8$, BĐT tương đương:
$$2(abc)^2 + a^2b^2(a - b)^2 + b^2c^2(b - c)^2 + c^2a^2(c - a)^2 + 2a^4(b - c)^2 + 2b^4(c - a)^2 + 2c^4(a - b)^2 \ge 0$$
(luôn đúng).

*Nhận xét (Trần Hữu Nam):* Các bạn giải đúng: Trần Hà Trang (Vĩnh Phúc), Lưu Diệp Chi (Thái Bình), Nguyễn Chánh Thiện (TP. Hồ Chí Minh), Ngô Văn Trường, Trần Quang Nhật, Nguyễn Văn Đức Thắng (Nghệ An), Lê Tuấn Hiệp (Hưng Yên), Nguyễn Hồng Phúc, Nguyễn Lệ Nhật Minh, Hoàng Kim Lộc (Quảng Bình), Huỳnh Trần Gia Huy (Phú Yên).

---

**Bài T7/562.** *Tồn tại hay không tập hợp hữu hạn $A \subset \mathbb{R}^+$ có không ít hơn $2$ phần tử thỏa mãn: Với mọi $a, b \in A, a \neq b$ thì $\sqrt{a} - \dfrac{2}{3}b \in A$?*

**Lời giải.**
*Cách 1.* Giả sử tồn tại $A = \{a_1, a_2, \ldots, a_n\}$ với $a_1 < a_2 < \cdots < a_n$. Nếu $n \ge 3$ thì $\sqrt{a_n} - \dfrac{2}{3}a_{n-1} < \cdots < \sqrt{a_n} - \dfrac{2}{3}a_1$. Nếu $\sqrt{a_n} - \dfrac{2}{3}a_1 < a_n$ thì chúng trùng với $a_1 < \cdots < a_{n-1}$, suy ra $a_1 = a_{n-1}$ (mâu thuẫn). Vậy $\sqrt{a_n} - \dfrac{2}{3}a_1 = a_n$ và tương tự $\sqrt{a_1} - \dfrac{2}{3}a_n = a_1$, giải hệ được $a_1 = a_n = \dfrac{9}{25}$ (vô lí). Nếu $|A| = 2$, $A = \{a, b\}$, hai khả năng đều cho $a = b = \dfrac{9}{25}$ (vô lí).

*Cách 2.* Gọi $m, M$ là phần tử nhỏ nhất và lớn nhất của $A$. Ta có $M \ge \sqrt{M} - \dfrac{2}{3}m$ và $\sqrt{m} - \dfrac{2}{3}M \ge m$. Cộng lại suy ra $\dfrac{1}{3}(M - m) \ge \sqrt{M} - \sqrt{m} \Rightarrow \sqrt{M} + \sqrt{m} \ge 3$ (*).
Mặt khác $\sqrt{m} \ge \dfrac{2}{3}M + m \ge \dfrac{5}{3}m \Rightarrow m \le \dfrac{9}{25}$, và $\dfrac{2}{3}M < \sqrt{m} < \dfrac{3}{5} \Rightarrow M < \dfrac{9}{10}$. Khi đó $\sqrt{M} + \sqrt{m} < \sqrt{\dfrac{9}{10} } + \sqrt{\dfrac{9}{25} } < 2$, mâu thuẫn (*). Vậy không tồn tại tập hợp $A$.

*Nhận xét (Nguyễn Tiến Lâm):* Bạn Nguyễn Hồng Phúc (Quảng Bình) có lời giải đúng.

---

**Bài T8/562.** *Chứng minh rằng trong mọi tam giác nhọn $ABC$ ta luôn có*
$$h_a^2\left(\frac{1}{m_b^2} + \frac{1}{m_c^2}\right) + h_b^2\left(\frac{1}{m_c^2} + \frac{1}{m_a^2}\right) + h_c^2\left(\frac{1}{m_a^2} + \frac{1}{m_b^2}\right) \ge 6$$
*trong đó $h_a, h_b, h_c; m_a, m_b, m_c$ lần lượt là độ dài các đường cao và trung tuyến vẽ từ $A, B, C$.*

**Lời giải.** Sử dụng hai bổ đề:
- *Bổ đề 1:* $\cos A + \cos B + \cos C \le \dfrac{3}{2}$.
- *Bổ đề 2:* Trong tam giác nhọn $ABC$, $m_a \le \sqrt{\dfrac{b^2 + c^2}{2} }\cos\dfrac{A}{2}$ (vì $\dfrac{b^2+c^2}{2}\cos^2\dfrac{A}{2} - m_a^2 = \dfrac{(b^2+c^2-a^2)(b-c)^2}{8bc} \ge 0$).

Chú ý $h_a = \dfrac{bc}{2R}$, $a = 4R\sin\dfrac{A}{2}\cos\dfrac{A}{2}$. Từ bổ đề 2:
$$m_a \le \sqrt{\frac{b^2 + c^2}{2} }\cdot\frac{a}{4R\sin\dfrac{A}{2} } = \sqrt{\frac{h_b^2 + h_c^2}{8} }\cdot\frac{1}{\sin\dfrac{A}{2} } \Rightarrow \frac{h_b^2 + h_c^2}{m_a^2} \ge 8\sin^2\frac{A}{2}.$$
Cộng theo vòng tròn:
$$\text{VT} = \sum_{\text{cyc} } \frac{h_b^2 + h_c^2}{m_a^2} \ge 8\left(\sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}\right) = 4(3 - \cos A - \cos B - \cos C) \ge 4\left(3 - \frac{3}{2}\right) = 6.$$
Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

*Nhận xét (Hồ Quang Vinh):* Khen bạn Nguyễn Văn Đức Thắng (9A, THCS Quỳnh Trang, Nghệ An) đã có lời giải đúng.

---

**Bài T9/562.** *Tìm $m$ để phương trình sau đây có hai nghiệm thực phân biệt*
$$3^{x^2 - 2x + 1} - \log_5(x^2 - 2x + 6)^8 + 10 - \sqrt{-x^2 + 2x + m} = 0 \quad (1).$$

**Lời giải.** Viết lại $(1) \Leftrightarrow 3^{(x-1)^2} - 8\log_5[(x-1)^2 + 5] = -10 + \sqrt{m + 1 - (x-1)^2}$ (2).
- **TH1:** Nếu $m \le -1$ thì (2) vô nghiệm.
- **TH2:** Xét $m > -1$. Đặt $f(x) = 3^{(x-1)^2} - 8\log_5[(x-1)^2 + 5]$ trên $\mathbb{R}$, ta có:
$$f'(x) = 2(x - 1)\cdot\frac{3^{(x-1)^2}[(x-1)^2 + 5]\ln 3\ln 5 - 8}{[(x-1)^2 + 5]\ln 5}.$$
Vì tử số $\ge 5\ln 3\ln 5 - 8 > 0$ nên dấu của $f'(x)$ là dấu của $2(x - 1)$.

Xét $g(x) = -10 + \sqrt{m + 1 - (x-1)^2}$ trên $[1 - \sqrt{m+1}; 1 + \sqrt{m+1}]$, có $g'(x) = \dfrac{1-x}{\sqrt{m+1-(x-1)^2} }$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-06-2.svg' | relative_url }}" alt="Bảng biến thiên f(x) và g(x) trong Bài T9/562">
</figure>

Từ bảng biến thiên ta thấy phương trình (1) có hai nghiệm phân biệt $\Leftrightarrow -10 + \sqrt{m + 1} > -7 \Leftrightarrow \sqrt{m + 1} > 3 \Leftrightarrow m > 8$.

*Nhận xét (Như Hoàng):* Rất tiếc là Tòa soạn không nhận được lời giải nào cho bài này.

---

**Bài T10/562.** *Cho dãy số $(a_n)$ được định nghĩa bởi $a_1 = 9$ và $a_{n+1} = \dfrac{(n + 5)a_n + 22}{n + 3}$, $n \in \mathbb{N}^*$. Tìm tất cả các số nguyên dương $n$:*
a) *Mà $a_n$ là bình phương của một số nguyên.*
b) *Mà $a_n$ chia hết cho $2023$.*

**Lời giải.** *(Dựa trên lời giải của bạn Trần Hà Trang, 11A1, THPT chuyên Vĩnh Phúc)*
a) Ta có $(a_{n+1} + 11)(n + 3) = (a_n + 11)(n + 5) \Leftrightarrow \dfrac{a_{n+1} + 11}{(n+5)(n+4)} = \dfrac{a_n + 11}{(n+4)(n+3)} = \dfrac{a_1 + 11}{20} = 1$.
Suy ra $a_n = (n + 4)(n + 3) - 11 = n^2 + 7n + 1$.
Ta có $(n + 1)^2 < a_n < (n + 4)^2$. Vậy để $a_n$ là số chính phương thì $a_n = (n + 2)^2 \Rightarrow n = 1$ ($a_1 = 9$) hoặc $a_n = (n + 3)^2 \Rightarrow n = 8$ ($a_8 = 121$).

b) $7 \mid 2023 \mid a_n \Rightarrow 7 \mid n^2 + 7n + 1 \Rightarrow n^2 \equiv -1 \pmod{7} \Rightarrow n^6 \equiv -1 \pmod{7}$, mâu thuẫn với định lý Fermat nhỏ $n^6 \equiv 1 \pmod{7}$. Vậy không tồn tại $n$ để $a_n \mathrel{\vdots} 2023$.

*Nhận xét (Đặng Hùng Thắng):* Các bạn có lời giải tốt: Phan Đại Hoàng (Nghệ An), Trương Văn Thuận (Bình Phước), Trần Hồng Vi (Đồng Tháp), Phan Trịnh Nguyên (Gia Lai), Huỳnh Trần Gia Huy (Phú Yên), Nguyễn Trí Hậu (Quảng Nam).

---

**Bài T11/562.** *Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x + y) - f(x)f(y) = f(xy) - 2xy - 1$ (1) với mọi $x, y \in \mathbb{R}$.*

**Lời giải.** Thay $y = 0$ vào (1): $(f(0) - 1)(f(x) + 1) = 0 \Rightarrow f(0) = 1$ hoặc $f(x) \equiv -1$ (loại vì không thỏa mãn (1)).

Với $f(0) = 1$, thay $x = 1, y = -1$ vào (1) được $1 - f(1)f(-1) = f(-1) + 1 \Leftrightarrow f(1) = -1$ hoặc $f(-1) = 0$.
- Nếu $f(1) = -1$: thay $y = 1$ vào (1) được $f(x + 1) = -2x - 1 \Rightarrow f(x) = -2x + 1$ (thỏa mãn).
- Nếu $f(1) = a \neq -1$, $f(-1) = 0$: thay $y = 1$ vào (1) được $f(x + 1) = (a + 1)f(x) - 2x - 1$ (2). Thay $x$ bởi $-x$ và $y = -1$ được $f(-x - 1) = f(x) - 2x - 1$. Kết hợp với (2) suy ra $f(t) = (a + 1)f(-t) + a(2t - 1)$ (3) và $f(-t) = (a + 1)f(t) + a(-2t - 1)$ (4). Từ (3) và (4) suy ra $(a^2 + 2a)f(t) = 2a^2t + a^2 + 2a$.
  - $a = -2$: vô nghiệm.
  - $a \neq 0, -2$: $f(t) = At + B$ với $f(0) = 1, f(-1) = 0 \Rightarrow f(t) = t + 1$ (thỏa mãn).
  - $a = 0$: từ (3) có $f$ là hàm chẵn. Thay $y$ bởi $-y$ trong (1) và trừ đi (1) được $f(x + y) - f(x - y) = -4xy$. Chọn $y = x$ được $f(2x) - 1 = -4x^2 \Rightarrow f(t) = -t^2 + 1$ (thỏa mãn).

*Kết luận:* $f(t) = -2t + 1$, $f(t) = t + 1$ và $f(t) = -t^2 + 1$.

*Nhận xét (Nguyễn Văn Mậu):* Các bạn giải đúng: Trần Ngọc Tuyên (Bình Định), Cù Thanh Bình (Hà Nam), Nguyễn Quang Minh (Hà Nội), Phan Đại Hoàng (Nghệ An), Nguyễn Tấn Nguyên Chương, Huỳnh Trần Gia Huy (Phú Yên), Hoàng Kim Lộc (Quảng Bình), Nguyễn Trí Hiền (Quảng Nam).

---

**Bài T12/562.** *Cho tam giác $ABC$ có đường tròn ngoại tiếp $(O)$ và đường tròn nội tiếp $(I)$. $D, E$ lần lượt là tiếp điểm của $(I)$ với $AB, AC$; $BI, CI$ theo thứ tự cắt lại $(O)$ tại $M, N$; $P, Q$ lần lượt đối xứng với $B, C$ qua $N, M$; $K, H$ lần lượt là trực tâm của các tam giác $BPD, CQE$. $S$ là giao điểm của $KQ$ và $HP$. Chứng minh rằng:*
a) *Các đường tròn ngoại tiếp tam giác $SQH, SPK$ cùng đi qua một điểm trên $MN$.*
b) *$AS$ vuông góc với $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ Bài T12/562">
</figure>

**Lời giải.** Kí hiệu $(XYZ)$ là đường tròn ngoại tiếp $\triangle XYZ$. Sử dụng hai bổ đề quen thuộc:
- *Bổ đề 1:* $A, I, M_a, I_a$ thẳng hàng và $M_aB = M_aC = M_aI = M_aI_a$ (với $M_a$ là giao thứ hai của $AI$ với $(O)$).
- *Bổ đề 2:* Nếu $\alpha, \beta, \alpha', \beta' > 0$ thỏa $\alpha + \beta = \alpha' + \beta' < \pi$ và $\dfrac{\sin\alpha}{\sin\beta} = \dfrac{\sin\alpha'}{\sin\beta'}$ thì $\alpha = \alpha', \beta = \beta'$.

a) Gọi $G = IP \cap HE$, $T = AI \cap MN$. Theo bổ đề 1, $MA = MI, NA = NI \Rightarrow T$ là trung điểm $AI$, và $NA = NI = NB = NP \Rightarrow A, I, P, B$ đồng viên và $IP \perp IB$. Từ đó tính góc định hướng:
$$(GI, GE) \equiv (IP, HE) \equiv (IB, CQ) \equiv (MB, MC) \equiv (AB, AC) \equiv 2(AI, AE) \equiv (TI, TE) \pmod{\pi},$$
nên $G, I, E, T$ đồng viên (2). Tương tự $AQ \perp AC$, kết hợp $HQ \perp AC$ suy ra $HA \equiv HQ \perp CA \Rightarrow HA \parallel EI$. Từ (2) suy ra $(HA, HG) \equiv (TA, TG) \pmod{\pi} \Rightarrow H, A, G, T$ đồng viên (3). Lại có $(HA, HG) \equiv (PA, PG) \pmod{\pi} \Rightarrow H, A, G, P$ đồng viên (4). Từ (3) và (4) suy ra $(PAH)$ đi qua $T$; tương tự $(QAK)$ đi qua $T$. Vậy $T$ là điểm Miquel của tứ giác toàn phần tạo bởi $AP, AQ, SP, SQ$, suy ra $(SQH)$ và $(SPK)$ cùng đi qua $T \in MN$.

b) Gọi $I_b, I_c$ là tâm bàng tiếp đối diện $B, C$; $R$ là trung điểm $IC$. Từ câu a) chứng minh $\triangle TPH \sim \triangle TIE$ cùng hướng, $\triangle TQK \sim \triangle TID$ cùng hướng, dẫn đến $\triangle TPK \sim \triangle THQ$ cùng hướng và $PK = QH$. Chứng minh $\triangle API \sim \triangle IBC$ và $\triangle APH \sim \triangle NBR$ cùng hướng, suy ra $\dfrac{AK}{AQ} = \dfrac{CI_b}{2MC}$, $\dfrac{AH}{AP} = \dfrac{CI_c}{2NB}$. Áp dụng định lí sin:
$$\frac{\sin\widehat{PAS} }{\sin\widehat{QAS} } = \frac{AQ}{AK}\cdot\frac{AH}{AP} = \frac{CI}{BI}\cdot\frac{CI_c}{BI_b} = \frac{\sin B}{\sin C} \quad (5).$$
Mặt khác $\widehat{PAQ} = 360^\circ - 90^\circ - 90^\circ - \widehat{A} = \widehat{B} + \widehat{C}$ (6). Theo bổ đề 2 từ (5) và (6) suy ra $\widehat{PAS} = \widehat{B}$, $\widehat{QAS} = \widehat{C}$. Vậy $(SA, BC) \equiv (AP, AB) \equiv \dfrac{\pi}{2} \pmod{\pi}$, tức $AS \perp BC$.

*Nhận xét (Nguyễn Minh Hà):* Lời giải phần b dựa vào ý tưởng của bạn Nguyễn Trí Hậu (Quảng Nam); ngoài ra còn có bạn Lê Bảo Khánh (Đồng Nai).

---

**Bài L1/562.** *Trong thí nghiệm giao thoa ánh sáng với khe Y-âng, nguồn sáng $S$ phát bức xạ đơn sắc $\lambda$, màn quan sát cách mặt phẳng hai khe một khoảng không đổi $D$, khoảng cách giữa hai khe $S_1S_2 = a$ có thể thay đổi (nhưng $S_1, S_2$ luôn cách đều $S$). Xét điểm $M$ trên màn, lúc đầu là vân tối thứ $3$. Nếu lần lượt giảm hoặc tăng khoảng cách $S_1S_2$ một lượng $\Delta a$ thì tại $M$ là vân sáng bậc $n$ và bậc $3n$. Nếu tăng khoảng cách $S_1S_2$ thêm $2\Delta a$ thì tại $M$ là vân sáng hay vân tối, bậc hoặc thứ bao nhiêu?*

**Lời giải.** Lúc đầu tại $M$ là vân tối thứ 3: $x_M = 2{,}5\dfrac{\lambda D}{a}$ (1).
Khi giảm/tăng $S_1S_2$ một lượng $\Delta a$: $x_M = n\dfrac{\lambda D}{a - \Delta a} = 3n\dfrac{\lambda D}{a + \Delta a} \Rightarrow \Delta a = \dfrac{a}{2}$.
Khi tăng $S_1S_2$ thêm $2\Delta a$: $x_M = n'\dfrac{\lambda D}{a + 2\Delta a} = n'\dfrac{\lambda D}{2a}$. Từ (1) suy ra $2{,}5 = \dfrac{n'}{2} \Rightarrow n' = 5$. Vậy tại $M$ là vân sáng bậc $5$.

*Nhận xét (Đinh Thị Thái Quỳnh):* Chúc mừng Phạm Xuân Khánh (Đồng Nai) và Nguyễn Lệ Nhật Minh (Quảng Bình) có lời giải đúng.

---

**Bài L2/562.** *Đoạn mạch điện $AB$ gồm hai đoạn mạch $AM$ và $MB$ nối tiếp nhau. Trên đoạn $AM$ chứa điện trở và cuộn dây thuần cảm, trên đoạn $MB$ chỉ chứa tụ điện có điện dung thay đổi được. Đặt vào hai đầu $A, B$ một điện áp xoay chiều $u = U\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{3}\right)\text{ (V)}$ và điều chỉnh điện dung của tụ sao cho điện áp hiệu dụng trên đoạn mạch $MB$ đạt cực đại. Biết rằng khi đó điện áp trên đoạn mạch $MB$ có biểu thức là $u_{MB} = 120\sqrt{2}\cos\left(100\pi t + \dfrac{\pi}{6}\right)\text{ (V)}$ và công suất tiêu thụ trên đoạn mạch $AB$ là $\mathcal{P} = 18\sqrt{3}\text{ (W)}$. Tính độ tự cảm của cuộn dây.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/566/figures/fig-06-4.svg' | relative_url }}" alt="Sơ đồ mạch điện và giản đồ vectơ Bài L2/562">
</figure>

**Lời giải.** Khi $U_{C\max}$ thì $\vec{U}_{AM} \perp \vec{U}_{AB}$. Theo đề bài $u_{MB}$ chậm pha hơn $u_{AB}$ góc $30^\circ \Rightarrow \widehat{ABM} = \widehat{MAN} = 30^\circ$.
Ta có:
$$U_{AM} = U_{MB}\sin 30^\circ = 60\text{ V}, \quad U_R = U_{AM}\cos 30^\circ = 30\sqrt{3}\text{ V}, \quad U_L = U_{AM}\sin 30^\circ = 30\text{ V}.$$
$$R = \frac{U_R^2}{\mathcal{P} } = 50\sqrt{3}\ \Omega, \quad \frac{Z_L}{R} = \frac{U_L}{U_R} = \frac{1}{\sqrt{3} } \Rightarrow Z_L = 50\ \Omega \Rightarrow L = \frac{1}{2\pi}\text{ (H)}.$$

*Nhận xét (Nguyễn Xuân Quang):* Chúc mừng Phạm Xuân Khánh (Đồng Nai) đã có lời giải đúng.
