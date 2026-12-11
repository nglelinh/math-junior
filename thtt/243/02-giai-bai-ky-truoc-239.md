---
layout: thtt_article
title: "Giải bài kì trước (Các bài T1/239 – T10/239 và L1/239 – L2/239)"
slug: "02-giai-bai-ky-truoc-239"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 243
month: "09"
year: 1997
magazine_pages: "2–8"
pages: "2–8"
lang: vi
permalink: /thtt/243/02-giai-bai-ky-truoc-239/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước — THTT Số 243">
</figure>

## Bài T1/239

**Đề bài.** Cho ba số thực $a, b, c$ không âm, thỏa mãn $a^2 + b^2 + c^2 = 1$. Chứng minh rằng:
$$a + b + c \le 2abc + \sqrt{2}.$$

**Lời giải** *(của Lưu Tiến Đức, 8B, Chuyên Ứng Hòa, Hà Tây)*.

Ta có:
$$\begin{aligned}
a + b + c \le 2abc + \sqrt{2} &\iff a + b + c - 2abc \le \sqrt{2} \\
&\iff (a + b + c)^2 - 4abc(a + b + c) + 4a^2b^2c^2 \le 2 \\
&\iff 1 + 2ab + 2bc + 2ca + 8a^2b^2c^2 - 4abc(a + b + c) - 4a^2b^2c^2 \le 2 \\
&\iff (2ab - 1)(2bc - 1)(2ca - 1) - 4a^2b^2c^2 \le 0 \quad (1).
\end{aligned}$$

Từ điều kiện $a^2 + b^2 + c^2 = 1$ ta dễ dàng suy ra:
$$2ab - 1 \le 0, \qquad 2bc - 1 \le 0, \qquad 2ca - 1 \le 0.$$

Vậy $(1)$ đúng. Từ đó suy ra điều phải chứng minh.

Dấu "$=$" xảy ra khi và chỉ khi một trong ba số $a, b, c$ bằng không và hai số còn lại bằng nhau và bằng $\dfrac{1}{\sqrt{2}}$.

**Nhận xét.**
1. Rất nhiều bạn giải được bài này, trong đó có nhiều lời giải tốt (như Đỗ Quang Khánh, Quảng Ninh; Trần Lan Phương, Phú Thọ; Vũ Mạnh Cường, Vĩnh Phúc; Nguyễn Ngô Lâm, Lê Cường, Hà Nội; Nguyễn Xuân Thành, Hải Phòng; Nguyễn Quỳnh Hoa, Hải Dương; Doãn Quý Hiếu, Nguyễn Tất Thành, Nam Định; Trịnh Quang Minh, Thanh Hóa; Hoàng Minh Sơn, Nghệ An; Đặng Văn Cảnh, Hà Tĩnh; Định Trung Hiếu, Thừa Thiên – Huế; Phan Thị Ngọc Xuân, Đồng Nai; Nguyễn Hoàng Quân, Vĩnh Long; Lương Thế Nhân, Bạc Liêu...).
2. Các bạn Đào Thị Mai Anh (Hà Tây), Phan Việt Bắc, Nguyễn Thanh Quỳnh (Nghệ An) có nhận xét đúng rằng: Bài toán này chính là câu 1) của bài T8/233 đã được giải trong số 3 (237), 1997.
3. Một số bạn (Đỗ Thanh Hiền, Hà Tây; Hoàng Tùng, Bắc Ninh; Trần Ngọc Đức, Hưng Yên; Nguyễn An Trung, Hà Nam; Trần Tùng, Nam Định; Ninh Văn Tuấn, Ninh Bình; Lê Tất Thắng, Đào Xuân Hoàng, Hà Tĩnh; Huỳnh Minh Việt, Quảng Nam) đã phát biểu và giải bài toán tổng quát:
   > Cho 3 số thực $a, b, c$ thỏa mãn $a^2 + b^2 + c^2 = k > 0$. Chứng minh rằng:
   > $$\frac{2abc}{k} - \sqrt{2k} \le a + b + c \le \frac{2abc}{k} + \sqrt{2k}.$$

*Tố Nguyên*

## Bài T2/239

*(Trong bản in gốc ghi nhầm số đề là Bài T2/139.)*

**Đề bài.** Xác định $x, y$ để biểu thức sau đạt giá trị nhỏ nhất:
$$x^4 - 8xy - x^3y + x^2y^2 - xy^3 + y^4 + 1997.$$

**Lời giải** *(của hầu hết các bạn)*.

Gọi biểu thức là $A$ thì ta có:
$$A = (x - y)^2(x^2 + xy + y^2) + (xy - 4)^2 + 1981.$$

Do đó $A \ge 1981$ với mọi $x, y$. Mặt khác:
$$A = 1981 \iff \begin{cases} (x - y)^2(x^2 + xy + y^2) = 0 \\ (xy - 4)^2 = 0 \end{cases} \iff \begin{cases} x = y \\ xy = 4 \end{cases} \iff x = y = \pm 2.$$

Suy ra $A$ nhỏ nhất là $1981 \iff x = y = \pm 2$.

**Nhận xét.**
1. Gần 300 bạn gửi lời giải, nhưng đến 41 bạn khi giải hệ cuối cùng chỉ tìm ra $x = y = 2$! Ngoài ra có 2 bạn chứng minh $A \ge 1965$ và không tìm được $x, y$ để $A = 1965$ rồi kết luận không có $x, y$ để $A$ nhỏ nhất. Bất đẳng thức của 2 bạn quá "lỏng" nên lẽ ra phải đi đến kết luận: đánh giá $A$ bằng con đường khác "chặt" hơn!
2. Để chứng minh $(x - y)^2(x^2 + xy + y^2) \ge 0\ \forall x, y$ chỉ cần viết $x^2 + xy + y^2 = \left(x + \dfrac{y}{2}\right)^2 + \dfrac{3}{4}y^2$, nhưng một số bạn lí luận quá phức tạp. Một số bạn viết $(x - y)^2(x^2 + xy + y^2) = (x - y)(x^3 - y^3)$ và lí luận $x - y$ cùng dấu với $x^3 - y^3$ cũng được kết quả.

*Lê Thống Nhất*

## Bài T3/239

**Đề bài.** Chứng minh rằng có thể dùng 8 màu để tô tất cả các đỉnh của hai con xúc xắc sao cho hai điều kiện sau đây đồng thời thỏa mãn:
1. Trong mỗi con xúc xắc, không có 2 đỉnh nào được tô cùng màu.
2. Tổng số màu ở hai mặt bất kì (một mặt thuộc xúc xắc này, một mặt thuộc xúc xắc kia) không vượt quá 6.

**Lời giải.** Ta có thể tô như ở hình dưới đây, trong đó các số $1, 2, 3, \dots, 8$ là các tên đặt cho 8 màu đôi một khác nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t3-239.svg' | relative_url }}" alt="Cách tô màu 8 đỉnh của hai con xúc xắc I và II">
  <figcaption>Cách đánh số màu 8 đỉnh hai con xúc xắc I và II</figcaption>
</figure>

Trước hết, dễ dàng thấy điều kiện 1) đã được thỏa mãn. Ta sẽ kiểm tra xem điều kiện 2) có được thỏa mãn hay không bằng cách xét mỗi mặt của xúc xắc I với từng mặt của xúc xắc II.

Do trong xúc xắc I mặt bên trái gồm toàn số lẻ, mặt bên phải gồm toàn số chẵn trong khi trong xúc xắc II mỗi mặt đều gồm hai số chẵn, hai số lẻ nên dễ dàng thấy hai mặt đó của I đã được kiểm tra xong.

Đối với cặp mặt trên và mặt đáy của xúc xắc I, ta sẽ tìm cách đưa về trường hợp tương tự như trên bằng cách đánh số lại một số đỉnh của hai con xúc xắc như sau: $1 \to 10$; $3 \to 30$; $8 \to 81$; $6 \to 61$. Dễ dàng thấy sau khi đánh số lại thì mặt trên của xúc xắc I sẽ gồm toàn số chẵn đồng thời mặt đáy gồm toàn số lẻ, trong khi đó trong xúc xắc II mỗi mặt vẫn gồm hai số chẵn và hai số lẻ, và hai mặt đó của xúc xắc I đã được kiểm tra xong.

Còn mặt trước và mặt sau của xúc xắc I thì sẽ được kiểm tra bằng cách đánh số lại (xuất phát từ cách đánh số lúc đầu) như sau: $1 \to 10$; $7 \to 70$; $4 \to 41$; $6 \to 61$. Dễ dàng kiểm tra tương tự như trên. Vậy cách tô màu nêu trên là một giải đáp cần tìm.

**Nhận xét.** Có 10 bạn giải bài này trong số đó có một bạn giải sai. Các bạn giải đúng gồm: Hoàng Thanh Tâm (An Giang), Võ Bá Thi (Bến Tre), Nguyễn Phong Thiên, Lương Việt Cường (Hải Phòng), Nguyễn Huy Vũ, Hà Văn Đạt (Nghệ An), Hà Quang Chiến (Phú Thọ), Lê Anh Vinh, Nguyễn Thanh Trà (Hà Nội).

*Đặng Viễn*

## Bài T4/239

**Đề bài.** Cho tam giác cân $ABC$ ($AB = AC$). Biết $\widehat{BAC} = 20^\circ$; $AB = AC = b$, $BC = a$. Chứng minh rằng:
$$a^3 + b^3 = 3ab^2.$$

**Lời giải.**

**Cách 1.** Hạ đường cao $AH \Rightarrow \widehat{A}_1 = 10^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t4-239a.svg' | relative_url }}" alt="Cách 1 bài T4/239: tam giác cân ABC với đường cao AH">
  <figcaption>Hình bài T4/239 (Cách 1)</figcaption>
</figure>

Ta có:
$$\sin 10^\circ = \frac{a}{2b} \implies a = 2b \sin 10^\circ.$$

Áp dụng hằng đẳng thức $a^3 + b^3 = (a + b)(a^2 - ab + b^2)$ (hay thay trực tiếp $a = 2b\sin 10^\circ$) ta có:
$$a^3 + b^3 = 8b^3 \sin^3 10^\circ + b^3 = b^3(8\sin^3 10^\circ + 1) \quad (1).$$

Sử dụng công thức $\sin 3x = 3\sin x - 4\sin^3 x$ ta có:
$$\sin 30^\circ = 3\sin 10^\circ - 4\sin^3 10^\circ \implies 4\sin^3 10^\circ = 3\sin 10^\circ - \frac{1}{2}.$$

Thay vào $(1)$ ta được:
$$a^3 + b^3 = 6b^3 \sin 10^\circ = 3ab^2.$$

**Cách 2.** Trên $AC$ lấy điểm $D$ sao cho $\widehat{ABD} = 60^\circ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t4-239b.svg' | relative_url }}" alt="Cách 2 bài T4/239: điểm D trên AC sao cho góc ABD = 60 độ, DE vuông góc AB">
  <figcaption>Hình bài T4/239 (Cách 2)</figcaption>
</figure>

Dễ thấy $\triangle BCD$ cân ở $B$ và $\triangle BDC \sim \triangle ABC \Rightarrow \dfrac{DC}{BC} = \dfrac{BC}{AC} \Rightarrow DC = \dfrac{BC^2}{AC} = \dfrac{a^2}{b}$.

Mà $AD = AC - DC$ nên:
$$AD = b - \frac{a^2}{b} = \frac{b^2 - a^2}{b}.$$

Mặt khác hạ $DE \perp AB$ ta có $BE = \dfrac{a}{2}$, $DE = \dfrac{\sqrt{3}}{2}a$. Mà $AE = AB - BE$ nên $AE = \dfrac{2b - a}{2}$. Áp dụng định lí Pitago ta có $AE^2 + ED^2 = AD^2$ hay:
$$\left(\frac{2b - a}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}a\right)^2 = \left(\frac{b^2 - a^2}{b}\right)^2 \iff a^4 + ab^3 = 3a^2b^2 \iff a^3 + b^3 = 3ab^2.$$

**Nhận xét.**
1. Đa số các bạn giải theo cách thứ nhất. Nhiều bạn giải rất dài. Bạn Ngô Hoàng Quý lớp 7C trường Hà Nội – Amsterdam đã giải được bằng 3 cách.
2. Nhiều bạn có lời giải đúng và gọn (như Lê Trung Thành, Hòa Bình; Vũ Thái Hòa, Thái Nguyên; Nguyễn Việt Phương, Phú Thọ; Hoàng Tùng, Bắc Ninh; Bùi Huy Thiện, Lưu Tiến Đức, Hà Tây; Lê Quang Vinh, Thái Bình; Lê Cường, Trần Tất Đạt, Hà Nội; Trần Đức Hiếu, Nguyễn Tất Thành, Nam Định; Lưu Đức Thi, Trịnh Quang Minh, Thanh Hóa; Lê Việt Hà, Phan Thanh Minh, Nghệ An; Đặng Văn Cảnh, Hà Tĩnh; Đặng Thị Tố Như, Quảng Bình; Đinh Trung Hiếu, Thừa Thiên – Huế; Ngô Quốc Anh, Đắk Lắk; Trần Tuấn Anh, Khánh Hòa; Trần Đình Học Hải, TP. HCM; Nguyễn Thành Tín, Long An; Nguyễn Hoàng Quân, Vĩnh Long; Trần Vĩnh Trung, Trà Vinh; Võ Bá Thi, Bến Tre; Lương Thế Nhân, Bạc Liêu...).

*Vũ Kim Thủy*

## Bài T5/239

**Đề bài.** Cho nửa đường tròn đường kính $AB$, bán kính $R$. $C$ là điểm chuyển động trên nửa đường tròn đó. Hạ $CH \perp AB$. Gọi $O_1$ và $O_2$ là tâm các đường tròn nội tiếp trong các tam giác $AHC$ và $BHC$. Tìm vị trí của điểm $C$ để đoạn $O_1O_2$ có độ dài lớn nhất và tính độ dài lớn nhất đó theo $R$.

**Lời giải.** Gọi $I$ là tâm đường tròn nội tiếp $\triangle ABC$ $(1)$ và $E$ là giao điểm của tia $CO_1$ với $AB$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t5-239.svg' | relative_url }}" alt="Hình bài T5/239: nửa đường tròn đường kính AB, O1 và O2 là tâm nội tiếp tam giác AHC và BHC">
  <figcaption>Hình bài T5/239</figcaption>
</figure>

Ta có $\triangle BCE$ cân đỉnh $B$ (vì $\widehat{CEB} = \widehat{A} + \widehat{ACE} = \widehat{HCB} + \widehat{HCE} = \widehat{ECB}$). Mà $BO_2$ là phân giác trong nên ta có $BO_2 \perp CO_1$. Chứng minh tương tự, ta cũng có $AO_1 \perp CO_2$ và suy ra $I$ là trực tâm $\triangle CO_1O_2$.

Gọi $K$ là giao điểm của tia $BO_2$ với $CO_1$, ta có $\widehat{O_2KC} = 90^\circ$. Mà $\widehat{O_2CK} = 45^\circ$ (vì $CO_1, CO_2$ là các tia phân giác của hai góc kề phụ nhau) nên $\triangle CO_2K$ vuông cân và ta có $KC = KO_2$. Suy ra $\triangle CKI = \triangle O_2KO_1$ (g.c.g) và do đó $O_1O_2 = CI$.

Như vậy bài toán trở thành tìm vị trí của $C$ sao cho $CI$ đạt max. Gọi $D$ là giao điểm của tia $CI$ với cung $AB$ (đối xứng với cung $ACB$ qua $AB$), do $(1)$ ta có $D$ là điểm chính giữa của cung này. Ta lại có $DI = DA = \text{kđ}$ (vì $\triangle DAI$ cân do $\widehat{DAI} = \widehat{DAB} + \widehat{BAI} = \widehat{DCB} + \widehat{CAI} = \widehat{ICA} + \widehat{CAI} = \widehat{DIA}$).

Như vậy, $CI = CD - DI = CD - DA$, mà $DA$ không đổi nên $CI$ đạt max khi và chỉ khi $CD$ đạt max tức bằng $2R$, hay $C$ là điểm chính giữa cung $AB$ đã cho. Khi đó:
$$O_1O_2 = CI = 2R - R\sqrt{2} = R(2 - \sqrt{2}).$$

**Nhận xét.** Có 119 bài giải, tất cả đều giải đúng tuy rằng lời giải còn hoặc dài dòng hoặc quá vắn tắt. Nhiều bạn có lời giải tốt (như Hoàng Minh Phúc, Phan Văn Anh, Nghệ An; Trần Trung Hiếu, Hải Phòng; Đặng Thị Tố Như, Quảng Bình; Lê Thành Công, Lê Quang Vinh, Thái Bình; Phan Long Yên Anh, Phú Yên; Nguyễn Thị Quyên, Thanh Hóa; Doãn Quý Hiếu, Nam Định; Hoàng Minh Hoàng, Hà Tây; Nguyễn Thế Nam, Hà Nội; Huỳnh Công Phước, Thừa Thiên – Huế; Phạm Ngọc Huy, Đồng Nai; Đinh Bá Khương, Quảng Nam...).

*Đặng Viễn*

## Bài T6/239

**Đề bài.** Chứng minh rằng nếu một cấp số nhân có $n$ số hạng ($n \ge 3$) là các số tự nhiên phân biệt và công bội cũng là một số tự nhiên thì tổng của tất cả $n$ số hạng đó không thể là lũy thừa của $5$.

**Lời giải** *(Dựa trên ý của các bạn Ngô Anh Tuấn 10CT ĐHSP Vinh, Phùng Đức Tuấn 11CT Hải Dương và Trần Chí Hòa PTNK Quảng Bình)*.

Giả sử có dãy số tự nhiên $a, qa, \dots, q^{n-1}a$ ($q > 1, n \ge 3, a \ge 1$) thỏa mãn đẳng thức:
$$a + qa + \dots + q^{n-1}a = 5^t.$$

Suy ra:
$$1 + q + \dots + q^{n-1} = 5^y \quad (1).$$

i) Ta thấy $n$ phải là số lẻ. Thật vậy nếu $n = 2m$ thì từ $(1)$:
$$5^y = \frac{q^n - 1}{q - 1} = \frac{q^{2m} - 1}{q - 1} = \left(\frac{q^m - 1}{q - 1}\right)(q^m + 1).$$
Vậy $q^m \equiv 1 \pmod 5$ và $q^m \equiv -1 \pmod 5$. Vô lí.

ii) Giả sử $n = 2m + 1$. Từ $(1)$ suy ra $q^n \equiv 1 \pmod 5$. Rõ ràng $q \not\equiv 0, -1 \pmod 5$. Nếu $q \equiv \pm 2 \pmod 5 \implies q^n \equiv \pm 2^n = \pm 2 \cdot 4^m \equiv \pm 2(-1)^m \equiv \pm 2 \pmod 5$. Vô lí. Vậy $q \equiv 1 \pmod 5$. Khi đó $1 + q + \dots + q^{n-1} \equiv n \pmod 5$. Suy ra $n = 5k$.

iii) Ta có:
$$\frac{q^{5k} - 1}{q - 1} = \left(\frac{q^5 - 1}{q - 1}\right)\left((q^5)^{k-1} + \dots + q^5 + 1\right) = 5^y$$
do đó $\dfrac{q^5 - 1}{q - 1} = 5^z$.

Mặt khác:
$$\frac{q^5 - 1}{q - 1} = \frac{((q - 1) + 1)^5 - 1}{q - 1} = (q - 1)^4 + 5(q - 1)^3 + 10(q - 1)^2 + 10(q - 1) + 5 \;\vdots\; 5$$
mà không chia hết cho $25$. Vậy $z = 1 \implies q = 1$. Vô lí. Bài toán được chứng minh.

**Nhận xét.** Bài toán này được khá nhiều bạn tham gia giải nhưng chỉ có một số ít bạn có lời giải tốt. Một số bạn có lời giải tương đối tốt: Lê Anh Vinh (Hà Nội), Lê Tuấn Anh (Thái Nguyên), Lê Thế Thành (Vĩnh Phú), Lê Duy Diễn (Thanh Hóa), Nguyễn Lê Lực (TP. Hồ Chí Minh), Nguyễn Đức Hạnh (Hà Nội).

*Đặng Hùng Thắng*

## Bài T7/239

**Đề bài.** Cho $0 \le a, b, c, d \le 1$. Chứng minh rằng:
$$\frac{a}{bcd + 2} + \frac{b}{cda + 2} + \frac{c}{dab + 2} + \frac{d}{abc + 2} \le 1 + \frac{1}{abcd + 2}.$$

**Lời giải** *(của Hoàng Tùng, 9CT Trường NK Tiên Sơn, Bắc Ninh; Nguyễn Mạnh Thắng, 8A Trường Chuyên Thạch Thất, Hà Tây; Đặng Đức Hạnh, Nguyễn Thái Thọ, 11T, 12T PTTH Phan Bội Châu, Nghệ An; và Nguyễn Ngọc Hải, 12A3 PTTH Lê Quý Đôn, Đà Nẵng)*.

$1^\circ)$ Để giải bài đã ra ta sẽ giải:

**Bài toán 1.** Cho $n \in \mathbb{N}, n > 1$. Cho số thực $\alpha > 0$ và cho $n$ số thực $a_1, a_2, \dots, a_n \in [0, 1]$. Chứng minh rằng:
$$\frac{a_1}{a_2a_3\dots a_n + \alpha} + \sum_{i=2}^{n-1} \frac{a_i}{a_1\dots a_{i-1}a_{i+1}\dots a_n + \alpha} + \frac{a_n}{a_1a_2\dots a_{n-1} + \alpha} \le 1 + \frac{n - 1 - \alpha}{a_1a_2\dots a_n + \alpha} \quad (1).$$
Hỏi dấu "$=$" xảy ra khi và chỉ khi nào?

**Lời giải.** Kí hiệu vế trái của $(1)$ là $F$. Khi đó, từ $a_1, a_2, \dots, a_n \in [0, 1]$ và $\alpha > 0$, suy ra:
$$F \le \sum_{i=1}^n \frac{a_i}{a_1a_2\dots a_n + \alpha} = \frac{\sum\limits_{i=1}^n a_i}{a_1a_2\dots a_n + \alpha} \quad (2).$$

Hơn nữa, từ $a_1, a_2, \dots, a_n \in [0, 1]$ ta còn có:
$$(1 - a_{i+1})(1 - a_1a_2\dots a_i) \ge 0, \quad \forall i = \overline{1, n-1}.$$

Suy ra:
$$\begin{aligned}
\sum_{i=1}^{n-1} (1 - a_{i+1})(1 - a_1a_2\dots a_i) \ge 0 &\iff n - 1 - \sum_{i=1}^{n-1} a_{i+1} + \sum_{i=1}^{n-1} (a_1a_2\dots a_ia_{i+1} - a_1a_2\dots a_i) \ge 0 \\
&\iff n - 1 - \sum_{i=1}^{n-1} a_{i+1} + (a_1a_2\dots a_n - a_1) \ge 0 \\
&\iff \sum_{i=1}^n a_i \le n - 1 + a_1a_2\dots a_n \quad (3).
\end{aligned}$$

Từ $(2)$ và $(3)$ ta được:
$$F \le \frac{n - 1 + a_1a_2\dots a_n}{a_1a_2\dots a_n + \alpha} = 1 + \frac{n - 1 - \alpha}{a_1a_2\dots a_n + \alpha} \quad (\text{Đpcm}).$$

Dấu "$=$" ở bất đẳng thức trên xảy ra $\iff$ dấu "$=$" xảy ra đồng thời ở $(2)$ và $(3)$ $\iff$ hoặc $a_i = 1\ \forall i = \overline{1, n}$ hoặc trong $n$ số $a_1, a_2, \dots, a_n$ có một số bằng $0$ và $(n - 1)$ số còn lại cùng bằng $1$.

$2^\circ)$ Bài đã ra là trường hợp đặc biệt của Bài toán 1, khi $n = 4$ và $\alpha = 2$.

**Nhận xét.**
$1^\circ)$ Giả sử có các số thực dương $q$ và $\beta$. Chọn $\alpha = \dfrac{q}{\beta^{n-1}}$, và với mỗi $i = \overline{1, n}$ đặt $a_i = \dfrac{b_i}{\beta}$. Khi đó, $\forall i = \overline{1, n}: a_i \in [0, 1] \iff b_i \in [0, \beta]$. Do vậy, ta còn có thể phát biểu Bài toán 1 dưới dạng:

**Bài toán 2.** Cho $n \in \mathbb{N}, n > 1$. Cho các số thực dương $q, \beta$ và cho $n$ số thực $b_i \in [0, \beta], i = \overline{1, n}$. Chứng minh rằng:
$$\frac{b_1}{b_2b_3\dots b_n + q} + \frac{b_2}{b_3\dots b_nb_1 + q} + \dots + \frac{b_n}{b_1b_2\dots b_{n-1} + q} \le \frac{1}{\beta^{n-2}}\left\{1 + \frac{\beta[(n - 1)\beta^{n-1} - q]}{b_1b_2\dots b_n + q\beta}\right\} \quad (4).$$
Hỏi dấu "$=$" xảy ra khi và chỉ khi nào?

$2^\circ)$ Một số bạn (Lê Văn Hải, Nguyễn Văn Đoan, Hoàng Trung Tuyến, Phạm Văn Thịnh) đã nêu ra bất đẳng thức $(1)$ nhưng không cho chứng minh cụ thể; bạn Đỗ Ngọc Đức (Hà Nội) nêu và chứng minh đúng $(4)$ nhưng chưa chỉ ra hết dấu "$=$".

$3^\circ)$ Nhiều bạn đề xuất và chứng minh một số bất đẳng thức khái quát hơn nhưng vẫn là trường hợp riêng của $(1)$.

$4^\circ)$ Bài toán sau là một khái quát hóa của Bài toán 1:

**Bài toán 3.** Cho $n, k \in \mathbb{N}; n > k \ge 1$ và $n \;\vdots\; k$. Cho các số thực dương $\alpha, \beta$ và cho $n$ số thực $a_i \in [0, \alpha], i = \overline{1, n}$. Chứng minh rằng:
$$\frac{a_1a_2\dots a_k}{a_{k+1}\dots a_n + \beta} + \frac{a_2a_3\dots a_{k+1}}{a_{k+2}\dots a_na_1 + \beta} + \dots + \frac{a_na_1\dots a_{k-1}}{a_k\dots a_{n-1} + \beta} \le \frac{1}{\alpha^{n-2k}}\left\{k + \frac{\alpha^k[(n - k)\alpha^{n-k} - k\beta]}{a_1a_2\dots a_n + \beta\alpha^k}\right\} \quad (5).$$
Hỏi dấu "$=$" xảy ra khi và chỉ khi nào?

$5^\circ)$ Khi coi các vế trái $F, F_1, F_2$ của các bất đẳng thức $(1), (4), (5)$ là các biểu thức của các biến số $a_1, a_2, \dots, a_n$, các bạn dễ dàng tìm được $\max F, \max F_1, \max F_2$ nhờ kết quả của các Bài toán 1, 2, 3.

$6^\circ)$ Nhiều bạn nhận xét rằng Bài T7/239 và Bài T7/235 là "hai anh em sinh đôi". Một số bạn cho rằng hai bài toán trên là một và kết luận sai về dấu "$=$" ở bài T7/235.

$7^\circ)$ Trong tổng số 369 bạn gửi lời giải cho Tòa soạn, có 4 bạn giải sai do suy luận sai cơ bản ("Từ $0 \le x \le y$ và $0 < u < v$ suy ra $\dfrac{x}{u} \le \dfrac{y}{v}$"), 5 bạn giải thiếu chính xác. Rất nhiều bạn trên cả nước đã cho lời giải tốt hơn cả (từ Bạc Liêu, TP. HCM, Đắk Lắk, Đà Lạt, Đồng Nai, Bình Định, Quảng Ngãi, Đà Nẵng, Huế, Hà Tĩnh, Nghệ An, Thanh Hóa, Nam Định, Thái Bình, Hà Tây, Hà Nội, Bắc Giang, Vĩnh Phúc, Phú Thọ, Yên Bái, Thái Nguyên, Quảng Ninh, Hải Phòng, Hưng Yên, Hải Dương, ĐHQG Hà Nội, ĐHSP Vinh, ĐHQG TP. HCM...).

*Nguyễn Khắc Minh*

## Bài T8/239

**Đề bài.** Biết rằng đa thức $f(x) = x^{2000} + a_1 x^{1999} + \dots + a_{1999}x + a_{2000}$ có 2000 nghiệm thực khác nhau và $a_{1995} = 1995$, $a_{1997} = 1997$. Chứng minh rằng $|a_{1996}| > 1996$.

**Lời giải** *(của đa số các bạn)*.

Do đa thức $f(x)$ có 2000 nghiệm thực phân biệt nên theo Định lí Rolle, thì $f'(x)$ có 1999 nghiệm thực phân biệt. Tương tự, $f''(x)$ có 1998 nghiệm phân biệt và $f'''(x)$ có 1997 nghiệm phân biệt. Mà:
$$f'''(x) = 2000 \cdot 1999 \cdot 1998 x^{1997} + \dots + 4 \cdot 3 \cdot 2 \cdot a_{1996} x + 3 \cdot 2 \cdot a_{1997}.$$

Do $f'''(0) = 3 \cdot 2 \cdot a_{1997} = 3 \cdot 2 \cdot 1997 \ne 0$ nên đa thức:
$$g(x) = x^{1997} f'''\left(\frac{1}{x}\right) = 6a_{1997}x^{1997} + 24a_{1996}x^{1996} + 60a_{1995}x^{1995} + \dots + b_1$$
cũng có 1997 nghiệm phân biệt, giả sử đó là $x_1, x_2, \dots, x_{1997}$. Theo Định lí Viét thì:
$$\sum_{i=1}^{1997} x_i = -\frac{24a_{1996}}{6a_{1997}}, \qquad \sum_{1 \le i < j \le 1997} x_i x_j = \frac{60 \cdot a_{1995}}{6 \cdot a_{1997}}.$$

Áp dụng bất đẳng thức Côsi, ta được:
$$\left(-\frac{24a_{1996}}{6 \cdot a_{1997}}\right)^2 = \left(\sum_{i=1}^{1997} x_i\right)^2 > 2\sum_{1 \le i < j \le 1997} x_i x_j = 2 \cdot \frac{60 \cdot a_{1995}}{6 \cdot a_{1997}}$$
$$\implies |a_{1996}| > \frac{1}{2}\sqrt{5 \cdot a_{1995} \cdot a_{1997}} > 2231 > 1996.$$

**Nhận xét.** Rất nhiều bạn đã chứng minh kết quả tổng quát sau đây: Nếu đa thức $f(x) = a_0 x^n + \dots + a_{n-1}x + a_n$ ($n \ge 2; a_0 a_n \ne 0$) có $n$ nghiệm thực phân biệt, thì:
$$a_{n-1}^2 > \frac{2n}{n - 1} a_n \cdot a_{n-2}.$$
Từ đó đã cho nhiều sự khái quát hóa của bài toán đã cho. Nhiều bạn có lời giải tốt (Đắk Lắk, Hải Phòng, Nghệ An, Thanh Hóa, Phú Thọ, Hà Nội, Bắc Giang, Quảng Bình, Đà Nẵng, Đồng Nai, TP. Hồ Chí Minh, Ninh Bình, Nam Định...).

*Nguyễn Văn Mậu*

## Bài T9/239

**Đề bài.** Cho đường tròn tâm $O$, bán kính $R$ và hai đường kính vuông góc $AB$ và $CD$. Trên hai bán kính $OC$ và $OD$ lần lượt lấy hai điểm $E$ và $F$ sao cho $EF = R$, $AF$ kéo dài cắt đường tròn ở $G$. Chứng minh rằng $AEG$ là một tam giác nhọn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t9-239.svg' | relative_url }}" alt="Hình bài T9/239: đường tròn (O, R), AB vuông góc CD, EF = R, AF cắt (O) tại G">
  <figcaption>Hình bài T9/239</figcaption>
</figure>

**Lời giải 1** *(Dựa theo Nguyễn Quỳnh Hoa, 9T, PTNK Hải Dương và một số bạn)*.

Trước hết, dễ thấy rằng:
$$\widehat{EGA} < \widehat{EFA} = \widehat{OFA} < 90^\circ, \qquad \widehat{EAG} < \widehat{CAG} < \widehat{CAD} = 90^\circ.$$

Vì vậy, để chứng minh tam giác $AEG$ là nhọn, ta chỉ cần chứng minh $\widehat{AEG} < 90^\circ$.

Dựng $EH \perp AG$ ($H \in AG$), ta được $\widehat{HEF} = \widehat{BAG}$ ($= 90^\circ - \widehat{OFA}$), suy ra $\triangle HEF \sim \triangle GAB$ và do đó:
$$\frac{EH}{AG} = \frac{EF}{AB} = \frac{1}{2}.$$

Tam giác $AEG$ có đường cao $EH$ bằng nửa cạnh đáy tương ứng $AG$ nên đường trung tuyến $EM$ xuất phát từ $E$ ($AM = MG = \dfrac{1}{2}AG$) lớn hơn $\dfrac{1}{2}AG$, suy ra $\widehat{AEG} < 90^\circ$ (đ.p.c.m.).

**Lời giải 2** *(Lê Trọng Vĩnh, 11T, và Mai Thanh Dũng, 12T, trường chuyên Nguyễn Du, Buôn Ma Thuột)*.

Nối $BD$ và $CG$, gọi $K$ là giao điểm của $BD$ và $CG$. Ta được $\widehat{CDB} = \widehat{CGA} = 45^\circ$ và do đó $KFDG$ là một tứ giác nội tiếp. Suy ra $\widehat{KFD} = 90^\circ$ và $\triangle FDK$ vuông cân ở $F$. Do đó $\triangle OAE = \triangle FEK$ (c.g.c) và từ đó ta được $\widehat{AEK} = 90^\circ$. Cuối cùng, vì $K \in [CG]$, nên $\widehat{CEK} < \widehat{CEG}$ và do đó $\widehat{AEG} < \widehat{AEK} = 90^\circ$, đ.p.c.m.

**Nhận xét.**
$1^\circ)$ Ngoài hai lời giải trên đây chỉ sử dụng kiến thức lớp 9, nhiều bạn khác cho lời giải dựa trên tính toán (hoặc sử dụng định lí hàm số côsin để chứng minh rằng $AE^2 + EG^2 > AG^2$, hoặc như hai bạn Lê Minh Đức, Yên Bái và Nguyễn Kim Sở, Phú Thọ sử dụng véctơ chứng minh $\cos\widehat{AEG} = \dfrac{\overrightarrow{EA}\cdot\overrightarrow{EG}}{EA \cdot EG} > 0$ suy ra $\widehat{AEG} < 90^\circ$).
$2^\circ)$ Nhiều bạn có nhận xét đúng rằng: Tam giác $AEG$ có thể là vuông ở $E$ khi $E \equiv C$ (lúc đó $F \equiv O$), vì vậy trong đầu bài phải chỉ rõ: $E \in [OC], E \ne O, E \ne C, F \in [OD], F \ne O, F \ne D$.
$3^\circ)$ Nhiều bạn có lời giải tốt và ngắn gọn (từ Hà Nội, Bắc Ninh, Hải Dương, Phú Thọ, Hà Tĩnh, Thanh Hóa, Nghệ An, Phú Yên, Đắk Lắk, Bạc Liêu...).

*Nguyễn Đăng Phát*

## Bài T10/239

**Đề bài.** Tìm điều kiện cần và đủ về hình hộp $ABCD.A'B'C'D'$ để hai tứ diện $AB'CD'$ và $A'BC'D$ nội tiếp hình hộp đó, có cùng tâm hình cầu nội tiếp.

**Lời giải.** Gọi $O$ là tâm hình hộp (giao điểm của bốn đường chéo $AC', BD', CA'$ và $DB'$, đồng thời cũng là trung điểm chung của chúng).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-t10-239.svg' | relative_url }}" alt="Hình hộp ABCD.A'B'C'D' và tứ diện nội tiếp AB'CD' có tâm O">
  <figcaption>Hình bài T10/239</figcaption>
</figure>

Thế thì phép đối xứng tâm $O$ biến hình hộp $ABCD.A'B'C'D'$ thành chính nó, trong đó các đỉnh $A, B, C, D$ theo thứ tự biến thành các đỉnh $C', D', A', B'$; do đó biến tứ diện $AB'CD'$ thành tứ diện $C'DA'B$. Và như vậy, phép đối xứng tâm $O$ cũng biến tâm $I_1$ hình cầu nội tiếp $AB'CD'$ thành tâm $I_2$ hình cầu nội tiếp $A'BC'D$. Từ đó suy ra:
$$I_1 \equiv I_2 \iff I_1 \equiv I_2 \equiv O \quad (1).$$

Mặt khác, lại biết rằng các trọng tâm $G_1$ và $G_2$ của hai tứ diện này trùng nhau và trùng với tâm $O$ của hình hộp: $G_1 \equiv G_2 \equiv O$ (một kết quả quen thuộc, hãy chứng minh!) $(2)$.

Từ $(1)$ và $(2)$ suy ra:
$$I_1 \equiv I_2 \iff I_1 \equiv G_1 \equiv O \text{ và } I_2 \equiv G_2 \equiv O.$$

Ngoài ra, có thể chứng minh rằng một tứ diện có trọng tâm trùng với tâm hình cầu nội tiếp là một tứ diện gần đều (và ngược lại). (Đây cũng là một kết quả quen thuộc nữa, hãy chứng minh!). Tuy nhiên, ở đây có thể chứng minh $AB'CD'$ là tứ diện gần đều như sau: Gọi $s_1, s_2, s_3$ và $s_4$ lần lượt là diện tích các mặt đối diện với các đỉnh $A, B', C$ và $D'$; thế thì ta có hệ thức véctơ (Bài toán T10/231):
$$s_1 \overrightarrow{OA} + s_2 \overrightarrow{OB'} + s_3 \overrightarrow{OC} + s_4 \overrightarrow{OD'} = \vec{0} \quad (3)$$
(vì $O$ là tâm hình cầu nội tiếp các tứ diện $AB'CD'$ và $A'BC'D$).

Mặt khác, lại vì $O$ là tâm hình hộp nên dễ dàng chứng minh được:
$$\overrightarrow{OA} + \overrightarrow{OC} = \overrightarrow{OB} + \overrightarrow{OD} = -\overrightarrow{OD'} - \overrightarrow{OB'}, \quad \text{hay là } \overrightarrow{OA} + \overrightarrow{OB'} + \overrightarrow{OC} + \overrightarrow{OD'} = \vec{0} \quad (4).$$

Vì ba véctơ $\overrightarrow{OB'}, \overrightarrow{OC}$ và $\overrightarrow{OD'}$ không đồng phẳng, nên từ $(3)$ và $(4)$ ta được: $s_1 = s_2 = s_3 = s_4$ và do đó, $AB'CD'$ là một tứ diện gần đều (một kết quả quen thuộc nữa, hãy chứng minh!). Và như vậy, các cạnh đối diện bằng nhau: $AC = B'D', AB' = CD', AD' = CB'$. Từ đó suy ra các mặt $ABCD, ABB'A'$ và $ADD'A'$ là những hình chữ nhật và do đó, hình hộp $ABCD.A'B'C'D'$ là một hình hộp chữ nhật.

Đảo lại (điều kiện đủ) cũng đúng. Thật vậy, nếu $ABCD.A'B'C'D'$ là một hình hộp chữ nhật thì các tứ diện $AB'CD'$ và $A'BC'D$ là gần đều, và do đó $I_1 \equiv G_1 \equiv O$ và $I_2 \equiv G_2 \equiv O$; suy ra $I_1 \equiv I_2\ (\equiv O)$.

**Nhận xét.**
$1^\circ)$ Lời giải trên đây sử dụng cả biến hình và véctơ là lời giải ngắn gọn hơn cả. Tuy nhiên, một số bạn chứng minh không cẩn thận, vội vàng kết luận các tứ diện $AB'CD'$ và $A'BC'D$ phải là tứ diện đều và hình hộp là hình lập phương!
$2^\circ)$ Không sử dụng véctơ, bạn Nguyễn Lê Lực (11T, ĐHQG TP. Hồ Chí Minh) đưa ra chứng minh $AB'CD'$ là tứ diện gần đều cũng ngắn gọn: Vì $O$ là trọng tâm tứ diện $AB'CD'$ nên $v(OAB'C) = v(OB'CD') = v(OCD'A) = v(OD'AB')$. Lại vì $O \equiv I_1$ cách đều các mặt của tứ diện $AB'CD'$ nên $s(AB'C) = s(B'CD') = s(CD'A) = s(D'AB')$ và do đó tứ diện $AB'CD'$ là tứ diện gần đều.
$3^\circ)$ Các bạn có lời giải tốt hơn cả: Nguyễn Lê Lực (TP. HCM), Nguyễn Vĩnh Trà (Trà Vinh), Trần Đức Thuận, Trần Chí Hòa (Quảng Bình), Ngô Anh Tuấn (Nghệ An), Nguyễn Văn Quang (Thanh Hóa), Đoàn Mạnh Hà (Hải Phòng).

*Nguyễn Đăng Phát*

## Bài L1/239

**Đề bài.** Thanh dài $AB$ gồm 2 mẫu đồng chất có độ dài như nhau ($AH = HB$) với trọng lượng $P$ và $2P$. Hai đầu cuối $A, B$ của thanh buộc 2 sợi chỉ $OA = OB$; $O$ là điểm treo. Khi cân bằng thanh $AB$ tạo với phương nằm ngang một góc bao nhiêu? $AB = OA = OB = a$.

**Hướng dẫn giải.** Gọi $G$ là trọng tâm của thanh $AB$, ta có:
$$AG = \frac{\dfrac{a}{4}\cdot P + \dfrac{3}{4}a \cdot 2P}{3P} = \frac{7}{12}a.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-l1-239.svg' | relative_url }}" alt="Hình bài L1/239: thanh AB treo bởi hai sợi dây OA = OB = a">
  <figcaption>Hình bài L1/239</figcaption>
</figure>

Thanh $AB$ chịu tác dụng của 3 lực: trọng lực $\vec{P}' = 3\vec{P}$, lực căng dây $\vec{T}_1$ và $\vec{T}_2$. Thanh nằm cân bằng khi:
$$\vec{P}' + \vec{T}_1 + \vec{T}_2 = \vec{0};$$
khi đó, 3 lực $\vec{P}', \vec{T}_1$ và $\vec{T}_2$ phải có phương đồng quy tại $O$. Từ hình vẽ ta có $\widehat{HOG} = \alpha$ (2 góc có cạnh tương ứng vuông góc):
$$\operatorname{tg} \alpha = \frac{HG}{OH} = \frac{\dfrac{7a}{12} - \dfrac{a}{2}}{\dfrac{\sqrt{3}}{2}a} = \frac{\sqrt{3}}{18} \approx 0{,}0962 \implies \alpha \approx 5^\circ 30'.$$

**Nhận xét.** Nhiều em có lời giải đúng và ngắn gọn (Lê Doãn Cường, Đà Nẵng; Vũ Kỳ Nam, Đắk Lắk; Nguyễn Xuân Thắng, Đào Duy Tú, Thanh Hóa; Nguyễn Tài Tuấn, Nghệ An; Trần Anh Tuấn, Trà Vinh; Lê Trần Thế Duy, Quảng Ngãi; Dương Lê Nam, Quảng Bình; Đào Xuân Thân, Hòa Bình; Bùi Văn Thành, Phú Thọ; Nguyễn Văn Thuấn, Bắc Giang; Nguyễn Trung Dũng, Nam Định; Nguyễn Anh Tuấn, Long An; Nguyễn Quang Hưng, Yên Bái; Lê Hoài Ân, Phú Yên; Đào Tiến Phương, Phan Đỗ Chung, Hải Phòng...).

*Mai Anh*

## Bài L2/239

**Đề bài.** Dùng một nguồn điện có $U$ không đổi, 1 ampe kế chính xác có điện trở $R_A$, 1 vôn kế chính xác có điện trở $R_V$ để đo giá trị $R$ của 1 điện trở.
1. Hãy mắc chúng theo 2 sơ đồ, do đó có 4 số chỉ của 2 đồng hồ đo, thỏa mãn đủ các điều kiện:
   - Chỉ cần biết 2 số chỉ là tính được $R$;
   - Biết thêm một số chỉ nữa là tính được $R_A$;
   - Biết thêm một số chỉ còn lại sẽ tính nốt được $R_V$ và $U$.
2. Tính 4 số chỉ đó khi $R = 25\,\Omega$; $R_A = 1\,\Omega$; $R_V = 600\,\Omega$; $U = 62{,}5\,\text{V}$.

**Hướng dẫn giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/243/figures/fig-02-l2-239.svg' | relative_url }}" alt="Hai sơ đồ mạch điện (1) và (2) trong bài L2/239">
  <figcaption>Hai sơ đồ mạch điện (1) và (2)</figcaption>
</figure>

1) Với hai sơ đồ như hình vẽ, ta có:
$$U_{V1} = \frac{R R_V}{R + R_V} \cdot \frac{U}{\dfrac{R R_V}{R + R_V} + R_A} = \frac{R R_V U}{R R_V + R R_A + R_V R_A} \quad (1),$$
$$U_{V2} = \frac{R_A R_V U}{R R_V + R R_A + R_V R_A} \quad (2).$$

Lấy $(1)$ chia $(2)$ cho:
$$\frac{U_{V1}}{U_{V2}} = \frac{R}{R_A} \quad (3).$$

Theo định luật Ôm:
$$\frac{U_{V2}}{I_{A2}} = R_A \quad (4).$$

Nhân $(3)$ với $(4)$ cho:
$$R = \frac{U_{V1}}{I_{A2}} \quad (5).$$

- Đọc 2 số chỉ $U_{V1}$ và $I_{A2}$ sẽ tính được $R$.
- Đọc thêm số chỉ $U_{V2}$ (cùng $I_{A2}$) sẽ tính được $R_A = \dfrac{U_{V2}}{I_{A2}}$.
- Vì $\dfrac{U_{V1}}{I_{R1}} = R$ nên so với $(5)$ ta thấy $I_{R1} = I_{A2}$. Do đó:
  $$R_V = \frac{U_{V1}}{I_{V1}} = \frac{U_{V1}}{I_{A1} - I_{R1}} = \frac{U_{V1}}{I_{A1} - I_{A2}}.$$
  Đọc 3 số chỉ $U_{V1}, I_{A1}, I_{A2}$ sẽ tính được $R_V$.
- Đọc đủ 4 số chỉ sẽ tính được $U$:
  $$U = U_{V1} + I_{A1} \cdot R_A = U_{V1} + \frac{I_{A1} \cdot U_{V2}}{I_{A2}}.$$

2) Thay số $R = 25\,\Omega$, $R_A = 1\,\Omega$, $R_V = 600\,\Omega$, $U = 62{,}5\,\text{V}$ ta tính được:
$$I_{A1} = 2{,}5\,\text{A} \text{ (bản in gốc in nhầm } 25\,\text{A)}; \quad U_{V1} = 60\,\text{V}; \quad I_{A2} = 2{,}4\,\text{A}; \quad U_{V2} = 2{,}4\,\text{V}.$$

**Nhận xét.** Các em có lời giải đúng và gọn: Lương Minh Đức (Nghệ An), Đỗ Mạnh Hiền (TP. HCM / Nam Định), Phạm Văn Tập (Hải Phòng), Phạm Lê Ninh, Nguyễn Văn Thuấn (Bắc Giang), Nguyễn Trung Dũng (Nam Định).

*Mai Anh*
