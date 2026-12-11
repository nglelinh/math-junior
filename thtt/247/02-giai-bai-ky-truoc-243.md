---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 243: T1/243 – T10/243 và L1/243 – L2/243)"
slug: "02-giai-bai-ky-truoc-243"
section: "Giải bài kì trước"
author: "Tòa soạn Toán học và Tuổi trẻ"
issue: 247
month: "01"
year: 1998
magazine_pages: "3–10"
pages: "3–10"
lang: vi
permalink: /thtt/247/02-giai-bai-ky-truoc-243/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

## Bài T1/243

**Đề bài:** Chứng minh rằng tồn tại một số có $1997$ chữ số gồm toàn chữ số $1$ và $2$ sao cho số đó chia hết cho $2^{1997}$.

**Lời giải** *(của Nguyễn Huy Sơn, 8A, PT Nguyễn Trãi, Hải Dương và nhiều bạn)*:

Ta chứng minh bài toán tổng quát: *"Chứng minh rằng tồn tại một số có $n$ chữ số chia hết cho $2^n$ và số này chỉ viết bởi các chữ số $1$ và $2$"*.

Dùng phương pháp quy nạp toán học:

- Với $n = 1$, ta có số thỏa mãn là $2 \vdots 2^1$.
- Giả sử kết quả đúng với $n = k$, tức là có số $A$ gồm $k$ chữ số gồm toàn chữ số $1$ và $2$ mà $A \vdots 2^k$.
  - Nếu $A \vdots 2^{k + 1}$ thì $2 \cdot 10^k + A \vdots 2^{k + 1}$ nên chỉ cần viết thêm chữ số $2$ vào trước số $A$, ta được số $\overline{2A}$ gồm $k + 1$ chữ số chỉ gồm các chữ số $1$ và $2$.
  - Nếu $A \not\vdots 2^{k + 1}$ thì $10^k + A \vdots 2^{k + 1}$ nên chỉ cần viết thêm chữ số $1$ vào trước số $A$, ta được số $\overline{1A}$ thỏa mãn.

Tóm lại kết quả cũng đúng với $n = k + 1$. Vậy bài toán đúng với mọi số $n$ nguyên dương.

**Nhận xét:** 1) Hầu hết các bạn đều phát biểu và giải quyết bài toán tổng quát. 2) Các bạn có lời giải tốt và trình bày mạch lạc hơn là: Lê Nguyễn Anh Tuấn (TP Hồ Chí Minh), Đào Văn Nam (Hà Tây), Huỳnh Minh Việt (Quảng Nam), Lưu Đức Thi (Thanh Hóa), Hoàng Lê Lợi (Hà Nội), Đào Duy Hào (Phú Thọ), Trần Xuân Hải Hưng (Buôn Mê Thuột), Nguyễn Hoàng Sào (Nghệ An), Lương Thế Nhân (Bạc Liêu).

*LÊ THỐNG NHẤT*

---

## Bài T2/243

**Đề bài:** Giải phương trình:

$$\sqrt{4x^2 + 5x + 1} - 2\sqrt{x^2 - x + 1} = 9x - 3. \quad (1)$$

**Lời giải** *(của Dương Mạnh Hồng, 9A, THCS Thị trấn Hiệp Hòa, Bắc Giang)*:

Ta có:

$$(1) \Leftrightarrow \sqrt{4x^2 + 5x + 1} - \sqrt{4x^2 - 4x + 4} = 9x - 3. \quad (2)$$

Điều kiện để bài toán có nghĩa: $x \le -1$ hoặc $x \ge -\dfrac{1}{4}$.

Đặt $a = \sqrt{4x^2 + 5x + 1}\ (a \ge 0)$ và $b = \sqrt{4x^2 - 4x + 4}\ (b \ge 0)$.

Ta có $a^2 - b^2 = 9x - 3$. Kết hợp với $(2)$:

$$a - b = a^2 - b^2 \Leftrightarrow (a - b)(a + b - 1) = 0.$$

- **Trường hợp $a - b = 0$** hay $4x^2 + 5x + 1 = 4x^2 - 4x + 4 \Rightarrow x = \dfrac{1}{3}$.
- **Trường hợp $a + b - 1 = 0$** hay $a + b = 1$. Kết hợp với $(2)$: $a - b = 9x - 3$, ta có $2a = 9x - 2$, hay:

$$4x^2 + 5x + 1 = \frac{81}{4}x^2 - 9x + 1 \Leftrightarrow x(65x - 56) = 0 \Leftrightarrow \left[\begin{array}{l} x = 0 \\ x = \dfrac{56}{65}. \end{array}\right.$$

Thử thay $x = \dfrac{1}{3},\ x = 0,\ x = \dfrac{56}{65}$ vào $(1)$ ta thấy chỉ có $x = \dfrac{1}{3}$ và $x = \dfrac{56}{65}$ là nghiệm đúng $(1)$.

Vậy phương trình có các nghiệm là $x = \dfrac{1}{3}$ và $x = \dfrac{56}{65}$.

**Nhận xét:** 1. Đa số các bạn gửi lời giải đến đều thiếu nghiệm $x = \dfrac{56}{65}$ hoặc thừa nghiệm $x = 0$, và thiếu điều kiện để bài toán có nghĩa. 2. Tuyên dương các bạn có lời giải tốt như: Phạm Lâm Quý (Quảng Ninh), Lã Thành Công (Vĩnh Phúc), Nguyễn Mạnh Thắng (Hà Tây), Nguyễn Đình An (Hà Nội), Phạm Đức Hiệp, Phan Phương Mai (Hải Phòng), Cao Văn Duẩn (Nam Định), Lại Đức Phương (Hà Nam), Trần Thái Hoàng (Nghệ An), Nguyễn Bá Thông, Hà Linh (Hà Tĩnh) cùng nhiều bạn khác.

*TỐ NGUYÊN*

---

## Bài T3/243

**Đề bài:** Cho một hình lục giác đều. Tại mỗi đỉnh của lục giác có một con chim đậu. Vào cùng một lúc, tất cả sáu con chim đều bay lên khỏi vị trí của mình rồi sau đó, cũng vào cùng một lúc, chúng lại đậu xuống các đỉnh của lục giác (mỗi đỉnh chỉ có đúng một con chim đậu; các con chim không nhất thiết đậu xuống vị trí cũ của mình). Chứng minh rằng, tồn tại ba con chim sao cho tam giác tạo bởi các đỉnh mà chúng đậu trước khi bay lên bằng tam giác tạo bởi các đỉnh mà chúng đậu xuống.

**Lời giải** *(theo Đào Hải Long, 8A THCS Cầu Diễn – Từ Liêm – Hà Nội; Nguyễn Mạnh Thắng, 9A THCS Chuyên Thạch Thất; Lưu Tiến Đức, 9B THCS Nguyễn Thượng Hiền – Ứng Hòa – Hà Tây và Thu Phương, 9T3 PTNK Vĩnh Tường – Vĩnh Phúc)*:

Gọi $O$ là tâm của lục giác đều đã cho. Dễ thấy, hai tam giác mà mỗi tam giác có $2$ đỉnh đối xứng với nhau qua $O$ là hai tam giác bằng nhau $(1)$.

Xét hai con chim mà trước khi bay lên chúng đậu tại $2$ đỉnh, gọi là $A, B$, đối xứng với nhau qua $O$. Xảy ra:

- **Trường hợp 1:** Sau khi đậu xuống hai con chim đó đậu tại $2$ đỉnh đối xứng với nhau qua $O$. Chọn con chim thứ ba mà trước khi bay lên nó đậu tại đỉnh $C$ nào đó ($C \ne A, C \ne B$), ta sẽ có, theo $(1)$, ba con chim thỏa mãn yêu cầu đề bài.
- **Trường hợp 2:** Sau khi đậu xuống hai con chim nói trên đậu tại $2$ đỉnh gọi là $A', B'$ không đối xứng với nhau qua $O$. Lúc này, chọn con thứ ba là con chim mà sau khi đậu xuống nó đậu tại đỉnh $C'$ đối xứng với $A'$ (hoặc $B'$) qua $O$, ta sẽ có, theo $(1)$, ba con chim thỏa mãn yêu cầu đề bài.

**Nhận xét:** 1. Một số bạn, bằng phương pháp sử dụng nguyên lí Dirichlet, cũng cho bài toán lời giải ngắn gọn. 2. Trong tổng số 33 bạn gửi lời giải tới Tòa soạn, có 9 bạn cho lời giải sai. 3. Ngoài các bạn đã nêu tên ở trên, các bạn có lời giải tốt: Ngô Trung Hiếu, Huỳnh Công Thành (TP Hồ Chí Minh), Hà Linh (Hà Tĩnh), Nguyễn Hoài Anh (Hà Nội), Phạm Đức Hiệp (Hải Phòng).

*NGUYỄN KHẮC MINH*

---

## Bài T4/243

**Đề bài:** Cho tam giác $ABC$, phân giác trong $AD$ và trung tuyến $AM$. Đường tròn ngoại tiếp tam giác $ADM$ cắt $AB, AC$ tại các điểm tương ứng $E, F$. Gọi $I$ là trung điểm của $EF$ và $N, P$ lần lượt là giao điểm của đường thẳng $MI$ với các đường thẳng $AB, AC$. Tam giác $ANP$ là tam giác gì, tại sao?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-t4-243.svg' | relative_url }}" alt="Hình vẽ bài T4/243">
  <figcaption>Hình vẽ bài T4/243</figcaption>
</figure>

**Lời giải:**

Ta có $BE \cdot BA = BD \cdot BM \ (= OB^2 - R^2)$. Suy ra:

$$BE = \frac{BD \cdot BM}{BA}. \quad (1)$$

Tương tự:

$$CF = \frac{CD \cdot CM}{CA}. \quad (2)$$

Vì $AD$ là phân giác nên $\dfrac{BD}{DC} = \dfrac{AB}{AC}$ $(3)$. Do $(1), (2), (3)$ và $BM = CM$ nên $\dfrac{BD}{AB} = \dfrac{DC}{AC}$, từ đó $BE = CF$.

Gọi $J$ là trung điểm $EC \Rightarrow MJ \parallel BE$, suy ra $\widehat{M}_1 = \widehat{N}_1$.

Lại có $IJ \parallel CF$ nên $\widehat{I}_1 = \widehat{P}_2 = \widehat{P}_1$.

Mặt khác $IJ = \dfrac{1}{2}FC = \dfrac{1}{2}BE = JM$ nên $\widehat{I}_1 = \widehat{M}_1$.

Vậy $\widehat{N}_1 = \widehat{P}_1$, tức $\triangle ANP$ cân tại $A$.

**Nhận xét:** Rất nhiều bạn ở khắp các tỉnh thành (Phú Thọ, Thái Nguyên, Bắc Giang, Bắc Ninh, Vĩnh Phúc, Hà Tây, Hải Phòng, Hải Dương, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Hà Tĩnh, Thừa Thiên – Huế, Quảng Ngãi, Bình Định, Đắc Lắc) đã gửi lời giải tốt cho bài này, tiêu biểu như: Trần Ngọc Vinh, Nguyễn Đức Hạnh, Dương Mạnh Hồng, Phùng Văn Thủy, Trịnh Minh Đức, Nguyễn Mạnh Thắng, Vũ Ngọc Minh, Hoàng Thị Nguyệt Ánh, Nguyễn Thành Trung, Trần Quang Huy, Trần Đức Hiệu, Nguyễn Xuân Hòa, Phan Thanh Minh, Phan Đăng Khoa, Đinh Trung Hiếu, Hà Huy Đạt, Nguyễn Lương Hoàng, Ngô Quốc Anh...

*VŨ KIM THỦY*

---

## Bài T5/243

**Đề bài:** Cho tam giác vuông $ABC$ ($\widehat{C} = 90^\circ$), phân giác trong $CD = \sqrt{2}$. Trên cạnh huyền $AB$ lấy điểm $E$ sao cho bán kính đường tròn nội tiếp tam giác $CAE$ bằng bán kính đường tròn bàng tiếp góc $C$ của tam giác $CEB$. Tính bán kính các đường tròn đó.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-t5-243.svg' | relative_url }}" alt="Hình vẽ bài T5/243">
  <figcaption>Hình vẽ bài T5/243</figcaption>
</figure>

**Lời giải:**

Hạ đường cao $DF$ của $\triangle DCB$, ta có $DF \parallel AC$ và $\triangle CDF$ vuông cân nên $DF = FC = \dfrac{CD}{\sqrt{2}} = 1$ *(bản in gốc gõ nhầm là $CD\sqrt{2} = 1$)*. Áp dụng định lí Thales, ta có $DF : AC = BF : BC$ hay $1 : b = (a - 1) : a$, suy ra:

$$ab = a + b. \quad (1)$$

Gọi $(O_1), (O_2)$ tương ứng là đường tròn nội tiếp $\triangle ACE$ và đường tròn bàng tiếp góc $C$ của $\triangle BCE$; $r$ là bán kính của chúng; $I, J$ là các tiếp điểm tương ứng của chúng với $AB$.

Ta có $(O_1), (O_2)$ đối xứng qua $E$ nên $EI = EJ$. Từ tính chất của các đường tròn đó, ta có:

$$2EI = AE + CE - b; \qquad 2EJ = EB + a - CE.$$

Suy ra $AE + CE - b = EB + a - CE$, hay:

$$a + b = 2EC + AE - EB. \quad (2)$$

Mặt khác, ta lại có $S_{ABC} = S_{ACE} + S_{BCE}$, hay:

$$ab = r(b + AE + CE) + r(a + CE - EB) = r\bigl((a + b) + (2EC + AE - EB)\bigr). \quad (3)$$

Kết hợp $(1), (2), (3)$, ta có $a + b = r \cdot 2(a + b)$. Vậy $r = 0{,}5$.

**Nhận xét:** Chỉ có 29 bạn giải bài này, tất cả đều giải đúng nhưng phần lớn trình bày còn rườm rà. Lời giải tốt gồm có: Phan Thanh Gian (Bình Định), Triệu Tuấn Đạt (Hải Phòng), Lưu Tiến Đức (Hà Tây), Trần Quang Huy (Hà Nội), Phạm Nguyên Quý (Thừa Thiên – Huế), Huỳnh Công Thành (TP Hồ Chí Minh), Huỳnh Minh Việt (Quảng Nam).

*ĐẶNG VIỄN*

---

## Bài T6/243

**Đề bài:** Cho $2n$ số thực $a_1, a_2, \dots, a_n, b_1, b_2, \dots, b_n$. Giả sử rằng $\sum_{i=1}^n a_i \ne 0,\ \sum_{i=1}^n b_i \ne 0$. Chứng minh rằng ta luôn có bất đẳng thức:

$$\sum_{i=1}^n a_i b_i + \sqrt{\left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n b_i^2\right)} \ge \frac{2}{n}\left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n b_i\right),$$

dấu bằng xảy ra khi và chỉ khi:

$$\begin{cases} \dfrac{a_i}{\sum_{i=1}^n a_i} + \dfrac{b_i}{\sum_{i=1}^n b_i} = \dfrac{2}{n} \quad (\forall i = \overline{1, n}) \\[8pt] \left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n b_i\right) > 0. \end{cases} \quad (*)$$

**Lời giải** *(của nhiều bạn)*:

Đặt $a = \sum_{i=1}^n a_i$, $b = \sum_{i=1}^n b_i$, $c = \sum_{i=1}^n a_i^2$ và $d = \sum_{i=1}^n b_i^2$.

Áp dụng bất đẳng thức Bunhiacôpxki cho $2n$ số $a_1, a_2, \dots, a_n;\ 2b - nb_1, 2b - nb_2, \dots, 2b - nb_n$, ta được:

$$\left[\sum_{i=1}^n a_i(2b - nb_i)\right]^2 \le \left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n (2b - nb_i)^2\right)$$

$$\Leftrightarrow \left(2ab - n\sum_{i=1}^n a_i b_i\right)^2 \le c(4nb^2 - 4nb^2 + n^2 d) = n^2 cd$$

$$\Leftrightarrow \left|2ab - n\sum_{i=1}^n a_i b_i\right| \le n\sqrt{cd} \Rightarrow \frac{2}{n}ab - \sum_{i=1}^n a_i b_i \le \sqrt{cd}$$

$$\Leftrightarrow \sum_{i=1}^n a_i b_i + \sqrt{\left(\sum_{i=1}^n a_i^2\right)\left(\sum_{i=1}^n b_i^2\right)} \ge \frac{2}{n}\left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n b_i\right) \quad (\text{đpcm}).$$

Dấu "=" xảy ra khi và chỉ khi:

$$\begin{cases} 2ab - n\sum_{i=1}^n a_i b_i \ge 0 \\ \dfrac{2b - nb_1}{a_1} = \dfrac{2b - nb_2}{a_2} = \dots = \dfrac{2b - nb_n}{a_n} \end{cases} \quad (\text{I})$$

Từ tỉ lệ thức suy ra $\dfrac{2b - nb_i}{a_i} = \dfrac{nb}{a}\ \forall i = \overline{1, n}$ $(1)$ *(vì $\sum_{i=1}^n (2b - nb_i) = 2nb - nb = nb$)*. Từ $(1)$ có $2ba_i - na_i b_i = \dfrac{nb}{a}a_i^2 \Rightarrow 2ab - n\sum_{i=1}^n a_i b_i = \dfrac{nb}{a}c$.

Do đó:

$$(\text{I}) \Leftrightarrow \begin{cases} \dfrac{nbc}{a} \ge 0 \\ \dfrac{2b - nb_i}{a_i} = \dfrac{nb}{a} \quad \forall i = \overline{1, n} \end{cases} \Leftrightarrow \begin{cases} ab > 0 \quad (\text{do } nc > 0 \text{ và } ab \ne 0) \\ \dfrac{2}{n} - \dfrac{b_i}{b} = \dfrac{a_i}{a} \quad \forall i = \overline{1, n}, \end{cases}$$

hay:

$$\begin{cases} \left(\sum_{i=1}^n a_i\right)\left(\sum_{i=1}^n b_i\right) > 0 \\[8pt] \dfrac{a_i}{\sum_{i=1}^n a_i} + \dfrac{b_i}{\sum_{i=1}^n b_i} = \dfrac{2}{n} \quad \forall i = \overline{1, n}. \end{cases}$$

**Nhận xét:** 1. Do sơ suất nên trong đề bài đã in thiếu điều kiện $(*)$. Một số bạn, trong lời giải của mình, đã lưu ý Tòa soạn về thiếu sót đó. 2. Trong tổng số 132 bạn gửi lời giải tới Tòa soạn, có 48 bạn có lời giải sai do đã cho rằng "không mất tính tổng quát có thể giả sử $a_1 \le a_2 \le \dots \le a_n$ và $b_1 \le b_2 \le \dots \le b_n$". Việc giả sử như trên là không thể được vì $\sum_{i=1}^n a_i b_i$ phụ thuộc vào thứ tự tương đối của hai dãy. 3. Một số ít bạn sử dụng kiến thức về véctơ trong $\mathbb{R}^n$ nhưng chưa nắm vững nên thiếu chính xác. 4. Các bạn có lời giải tốt nhất gồm: Lê Anh Dũng (Đắc Lắc), Vũ Đức Phú (TP Hồ Chí Minh), Trần Tuấn Anh (Khánh Hòa), Văn Thị Nhiên (Quảng Trị), Vũ Đức Nghĩa, Lê Đức Hân (Thanh Hóa), Vũ Việt Tài (Nam Định), Lưu Tiến Đức, Nguyễn Mạnh Hà (Hà Tây), Lê Quang Tôn, Hoàng Vân, Nguyễn Đức Mạnh (Hà Nội), Thu Phương, Nguyễn Hoàng Anh... (Vĩnh Phúc), Hoàng Trường Gian, Trần Đại Nghĩa (Hải Dương), Trần Trung Hiếu, Nguyễn Mai Hưng (Hải Phòng), Lê Xuân Thành (Quảng Ninh), Nguyễn Lê Lục, Lê Quang Nắm (ĐHQG TP Hồ Chí Minh), Mai Hồng Chương, Nguyễn Trung Lập, Đinh Hữu Toàn, Hoàng Tùng, Nguyễn Phong Thiên, Phan Tuấn Sơn (ĐHQG Hà Nội).

*NGUYỄN KHẮC MINH*

---

## Bài T7/243

**Đề bài:** Tìm nghiệm nguyên dương của phương trình:

$$x^{1994} + y^{1994} = 4691^{4691}(x + y).$$

**Lời giải:**

Trước hết ta chứng minh bổ đề sau:

**Bổ đề:** *Nếu $p = 4k + 3\ (k \in \mathbb{N})$ là số nguyên tố và $x^2 + y^2 \vdots p$ thì $x \vdots p$ và $y \vdots p$.*

*Chứng minh:* Nếu có một số chia hết cho $p$ thì số còn lại cũng chia hết cho $p$. Giả sử $x \not\vdots p$ và $y \not\vdots p$. Khi đó $x^{p - 1} \equiv y^{p - 1} \equiv 1 \pmod p$ (theo định lí Fecma). Mặt khác ta có $x^2 \equiv -y^2 \pmod p \Rightarrow x^{p - 1} \equiv (-1)^{\frac{p - 1}{2}} y^{p - 1} \pmod p \Rightarrow (-1)^{\frac{p - 1}{2}} \equiv 1 \pmod p$. Mà $\dfrac{p - 1}{2}$ lẻ do đó $-1 \equiv 1 \pmod p$. Điều này không xảy ra.

Bây giờ ta chứng minh phương trình vô nghiệm. Giả sử trái lại. Nhận xét rằng $4691$ là số nguyên tố dạng $4k + 3$. Do đó vì $(x^{997})^2 + (y^{997})^2 \vdots 4691$ nên theo bổ đề ta có $x^{997} \vdots 4691,\ y^{997} \vdots 4691 \Rightarrow x = 4691 x_1,\ y = 4691 y_1$. Thay vào ta được:

$$4691^{1994}(x_1^{1994} + y_1^{1994}) = 4691^{4692}(x_1 + y_1) \Rightarrow x_1^{1994} + y_1^{1994} = 4691^{2698}(x_1 + y_1).$$

Lại áp dụng bổ đề ta có $x_1 = 4691 x_2,\ y_1 = 4691 y_2$. Thay vào ta dẫn đến:

$$x_2^{1994} + y_2^{1994} = 4691^{705}(x_2 + y_2).$$

Áp dụng bổ đề lần nữa ta lại có $x_2 = 4691 x_3,\ y_2 = 4691 y_3$ và:

$$4691^{1288}(x_3^{1994} + y_3^{1994}) = x_3 + y_3.$$

Đây là một điều vô lí (vì $x_3, y_3 \ge 1$ nên $x_3^{1994} + y_3^{1994} \ge x_3 + y_3$). Vậy phương trình đã cho vô nghiệm nguyên dương.

**Nhận xét:** Nhiều bạn giải đúng bài toán này. Tuyệt đại đa số các bạn có cách giải như đã nêu ở trên. Lời giải tốt thuộc về các bạn như: Dương Ngọc Sơn (Ninh Bình), Lê Văn Hiệp (Hải Dương), Trần Nam Dũng (Nghệ An), Đặng Hoàng Việt Hà (Bắc Giang), Võ Sỹ Nam (Hà Tĩnh), Lưu Ngọc Tuấn (Thanh Hóa), Lương Thế Nhân (Bạc Liêu), Đào Thị Mỹ Châu (Quảng Trị), Trần Quang Vinh (Nam Định), Hoàng Tùng (Hà Nội), Lê Anh Dũng (Đắc Lắc), Nguyễn Công Hoàn (Hà Tây), Nguyễn Minh Công (Hà Nội), Trần Văn Hà (Hải Phòng), Nguyễn Thị Minh Thoa (Hà Nội).

---

## Bài T8/243

**Đề bài:** Chứng minh:

$$4\operatorname{arctg}\frac{1}{5} + \operatorname{arctg} 2 + \operatorname{arctg} 3 - \operatorname{arctg}\frac{1}{239} = \pi.$$

**Lời giải** *(của đa số các bạn)*:

Đặt $4\operatorname{arctg}\dfrac{1}{5} + \operatorname{arctg} 2 = \alpha$; $\operatorname{arctg} 3 - \operatorname{arctg}\dfrac{1}{239} = \beta$.

Khi đó:

$$\operatorname{tg}\left(4\operatorname{arctg}\frac{1}{5}\right) = \frac{2\operatorname{tg}\left(2\operatorname{arctg}\frac{1}{5}\right)}{1 - \operatorname{tg}^2\left(2\operatorname{arctg}\frac{1}{5}\right)} = \frac{2 \cdot \dfrac{2/5}{1 - (1/5)^2}}{1 - \left[\dfrac{2/5}{1 - (1/5)^2}\right]^2} = \frac{120}{119}.$$

$$\operatorname{tg}\alpha = \frac{\operatorname{tg}\left(4\operatorname{arctg}\frac{1}{5}\right) + \operatorname{tg}(\operatorname{arctg} 2)}{1 - \operatorname{tg}\left(4\operatorname{arctg}\frac{1}{5}\right)\cdot \operatorname{tg}(\operatorname{arctg} 2)} = -\frac{358}{121},$$

$$\operatorname{tg}\beta = \frac{\operatorname{tg}(\operatorname{arctg} 3) - \operatorname{tg}\left(\operatorname{arctg}\frac{1}{239}\right)}{1 + \operatorname{tg}(\operatorname{arctg} 3)\cdot \operatorname{tg}\left(\operatorname{arctg}\frac{1}{239}\right)} = \frac{358}{121}.$$

Vậy $\operatorname{tg}\alpha = -\operatorname{tg}\beta$ hay $\alpha + \beta = k\pi\ (k \in \mathbb{Z})$.

Chú ý rằng $\operatorname{arctg}\dfrac{1}{5}, \operatorname{arctg} 2, \operatorname{arctg} 3, \operatorname{arctg}\dfrac{1}{239} \in \left(0, \dfrac{\pi}{2}\right)$ và $0 < \operatorname{arctg}\dfrac{1}{5} < \operatorname{arctg}\dfrac{1}{\sqrt{3}} = \dfrac{\pi}{6}$.

Do vậy:

$$0 < \alpha + \beta < 4 \cdot \frac{\pi}{6} + \frac{\pi}{2} + \frac{\pi}{2} = \frac{5\pi}{3} < 2\pi,$$

nên $0 < k\pi < 2\pi \Leftrightarrow 0 < k < 2$.

Vì $k \in \mathbb{Z}$ nên $k = 1$ và do đó $\alpha + \beta = \pi$ (đpcm).

**Nhận xét:** Tòa soạn nhận được rất nhiều bài giải và các bạn đều giải theo đề bài tiếng Anh. Tòa soạn thành thật xin lỗi đã in sai phần đề bài bằng tiếng Việt.

*NGUYỄN VĂN MẬU*

---

## Bài T9/243

**Đề bài:** Cho tam giác $ABC$ cân ở $A$. Dựng tia $Ax$ sao cho các góc nhị diện $\widehat{AB}$ và $\widehat{AC}$ của tam diện $A(BCx)$ bằng nhau. $S$ là một điểm chuyển động trên tia $Ax$. Tìm quỹ tích tâm đường tròn nội tiếp tam giác $SBC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-t9-243.svg' | relative_url }}" alt="Hình vẽ bài T9/243">
  <figcaption>Hình vẽ bài T9/243</figcaption>
</figure>

**Lời giải:**

Đối với góc tam diện $A(BCx)$, vì $\widehat{AB} = \widehat{AC}$ nên ta có $\widehat{BAx} = \widehat{CAx}$ và do đó cạnh $Ax$ nằm trong mặt phẳng trung trực $T[BC]$ của đoạn thẳng $BC$. Nói một cách khác, $T[BC]$ là mặt phẳng $(EAx)$, trong đó $E$ là trung điểm của $BC$. Cũng vì vậy, gọi $H$ là hình chiếu của $S$ xuống $\text{mp}(ABC)$ thì $H \in (AE)$ là trung trực của $BC$ và do đó $HB = HC$, suy ra $SB = SC$ và $SE \perp BC$ tại $E$.

Dựng đường thẳng $Cy \perp \text{mp}(CAx)$ và gọi $D = Cy \cap (EAx)$; vì $(CAx)$ và $(EAx)$ cố định nên $D$ cố định khi $S$ chạy trên tia $Ax$. Gọi $K$ là hình chiếu của $D$ xuống $\text{mp}(BCS)$, vì $(EAx) \perp (BCS)$ theo giao tuyến $(SE)$ và $D \in (EAx)$ nên $K$ là chân đường vuông góc hạ từ $D$ xuống $(SE)$. Lại vì $DC \perp \text{mp}(SAC)$ tại $C$ nên $DC \perp SC$ và do đó $KC \perp SC$ (định lí ba đường vuông góc). Vì lí do đối xứng nên $KB \perp SB$ tại $B$.

Gọi $I$ là tâm đường tròn nội tiếp tam giác cân $SBC$, theo một kết quả đã biết trong hình học phẳng thì $KI = KB = KC$. Lại vì $DK \perp \text{mp}(BCS)$ và $KI = KC$ nên ta có $DI = DC$ (không đổi). Tam giác $SBC$ cân ở $S$ nên $I \in SE$ và do đó $I \in \text{mp}(EAx) = T[BC]$ cố định. Trong mặt phẳng trung trực của $BC$, $I$ cách điểm $D$ cố định một khoảng không đổi $DC$, nên $I$ nằm trên đường tròn $\nu(D, \rho = DC)$, tâm $D$, bán kính $DC$.

Tuy nhiên, vì $S$ chỉ chuyển động trên tia $[Ax)$ nên dễ thấy rằng $I$ chuyển động trên cung $\overset{\frown}{I_0 I_1}$ của đường tròn $\nu(D, DC)$, trong đó $I_0$ là tâm đường tròn nội tiếp tam giác $ABC$ (cân ở $A$) và $I_1$ là điểm trên đường tròn đó sao cho tia $[EI_1) \parallel \text{tia } [Ax)$.

Phần đảo dành cho các bạn tự chứng minh.

**Kết luận:** Quỹ tích của $I$ là cung $\overset{\frown}{I_0 I_1} \setminus \{I_1\}$ (không kể điểm $I_1$) của đường tròn $\nu(D, DC)$ trong mặt phẳng trung trực của $BC$.

**Nhận xét:** 1) Một số bạn sử dụng phương pháp tọa độ, cũng cho lời giải đúng nhưng tính toán không gọn. 2) Đáng tiếc có một số bạn giải sai bài toán này hoặc vì không giới hạn được quỹ tích hoặc thậm chí kết luận quỹ tích của $I$ là cả mặt phẳng $(D, Ax)$! 3) Các bạn sau đây có lời giải tốt hơn cả: Dương Việt Hùng (Hà Nội), Trần Trung Hiếu (Hải Phòng) và Bùi Văn Bình (Thanh Hóa).

*NGUYỄN ĐĂNG PHÁT*

---

## Bài T10/243

**Đề bài:** Cho đường tròn tâm $O$, bán kính $1$. Dựng hai đường kính vuông góc $AB$ và $CD$. Một điểm $M$ chạy trên cung nhỏ $BD$, không trùng với $B$ hoặc $D$; $MA$ cắt $CD$ ở $E$, $MC$ cắt $AB$ ở $F$. Chứng minh rằng $OM$ đi qua trung điểm của $EF$ khi và chỉ khi đoạn $EF$ có độ dài ngắn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-t10-243.svg' | relative_url }}" alt="Hình vẽ bài T10/243">
  <figcaption>Hình vẽ bài T10/243</figcaption>
</figure>

**Lời giải 1** *(dựa theo Hoàng Tùng, 10A, PTCT, ĐHKHTN – ĐHQG Hà Nội)*:

a) Đặt $\widehat{MAB} = \alpha$, $\widehat{MCD} = \beta$ và $OE = x,\ OF = y$; ta tìm hệ thức ràng buộc giữa $x$ và $y$ khi $M$ chạy trên cung nhỏ $\overset{\frown}{BD}$.

Ta có $\widehat{AMC} = \widehat{CMB} = \dfrac{\pi}{4}$ và $MF$ là phân giác góc vuông $\widehat{AMB}$, do đó $\dfrac{FB}{FA} = \dfrac{MB}{MA} = \operatorname{tg}\alpha$. Từ đó ta được $\alpha + \beta = \dfrac{\pi}{4}$ và $\dfrac{1 - y}{1 + y} = x \Rightarrow xy + x + y = 1\ (0 < x, y < 1)$.

Lại vì theo bất đẳng thức Côsi: $xy \le \dfrac{x^2 + y^2}{2}$ và $x + y \le \sqrt{2(x^2 + y^2)}$, nên ta được (vì $x^2 + y^2 = EF^2$):

$$\frac{1}{2}EF^2 + EF\sqrt{2} \ge xy + x + y = 1,$$

hay là:

$$EF^2 + 2EF\sqrt{2} - 2 \ge 0 \Rightarrow (EF + \sqrt{2})^2 \ge 4 = 2^2 \Rightarrow EF \ge 2 - \sqrt{2}.$$

Vậy $EF$ có độ dài ngắn nhất bằng $2 - \sqrt{2} \Leftrightarrow x = y = \sqrt{2} - 1$. $(1)$

b) Gọi $I = OM \cap EF$; thế thì dễ thấy rằng:

$$\overrightarrow{IE} = -\overrightarrow{IF} \Leftrightarrow S_{\triangle OME} = S_{\triangle OMF} \Leftrightarrow OM \cdot OE \sin 2\beta = OM \cdot OF \sin 2\alpha$$

$$\Leftrightarrow x \sin\beta \cos\beta = y \sin\alpha \cos\alpha \Leftrightarrow x \frac{OF \cdot OC}{CF^2} = y \frac{OE \cdot OA}{AE^2} \Leftrightarrow \frac{xy}{CF^2} = \frac{xy}{AE^2}.$$

Do đó:

$$EI = IF \Leftrightarrow CF^2 = AE^2 \Leftrightarrow OF^2 = OE^2 \Leftrightarrow x = y. \quad (2)$$

Từ $(1)$ và $(2)$ ta được đ.p.c.m.

**Lời giải 2** *(dựa theo Lê Huy Bình, 11T PTTH Lam Sơn, Thanh Hóa và Phan Thị Thu Hằng, 11CT PTTH Lương Thế Vinh, Đồng Nai)*:

a) Cũng như lời giải 1, đặt $\widehat{MAB} = \alpha,\ \widehat{MCD} = \beta$ thì $\alpha + \beta = \dfrac{\pi}{4}$. Ta có:

$$EF^2 = OE^2 + OF^2 = \operatorname{tg}^2\alpha + \operatorname{tg}^2\beta \ge \frac{1}{2}(\operatorname{tg}\alpha + \operatorname{tg}\beta)^2.$$

Do đó:

$$EF = \sqrt{\operatorname{tg}^2\alpha + \operatorname{tg}^2\beta} \ge \frac{1}{\sqrt{2}}(\operatorname{tg}\alpha + \operatorname{tg}\beta) = \frac{1}{\sqrt{2}}\frac{\sin(\alpha + \beta)}{\cos\alpha\cos\beta} = \frac{1}{2\cos\alpha\cos\beta}$$

$$= \frac{1}{\cos(\alpha + \beta) + \cos(\alpha - \beta)} = \frac{1}{\frac{1}{\sqrt{2}} + \cos\left(2\alpha - \frac{\pi}{4}\right)} \ge \frac{1}{\frac{1}{\sqrt{2}} + 1} = \frac{\sqrt{2}}{\sqrt{2} + 1} = 2 - \sqrt{2}.$$

Vậy ta được:

$$EF_{\min} = 2 - \sqrt{2} = \sqrt{2}(\sqrt{2} - 1) \Leftrightarrow \begin{cases} \alpha = \beta \\ 2\alpha = \dfrac{\pi}{4} \end{cases} \Leftrightarrow \alpha = \beta = \frac{\pi}{8}.$$

b) $I = OM \cap EF$; thế thì $EI = IF \Leftrightarrow IE = IO = IF$. Lại có $IE = IO \Leftrightarrow \widehat{IOE} = \widehat{IEO} \Leftrightarrow 2\beta = \beta + \widehat{OFE} \Leftrightarrow ED = EF$. Tương tự $IO = IF \Leftrightarrow FB = FE$. Vậy ta được $EI = IF \Leftrightarrow ED = BF \Leftrightarrow OE = OF$, tức là $x = y$.

Đảo lại, $x = y \Rightarrow AE = CF \Rightarrow EF \parallel BD \parallel AC \Rightarrow I \in OM$. Từ đó, ta đi đến kết luận: $OM$ đi qua trung điểm của $[EF] \Leftrightarrow x = y$; từ $(1')$ và $(2')$, ta được đ.p.c.m.

**Lời giải 3** *(phương pháp tọa độ)*:

Chọn tâm $O$ đường tròn đơn vị làm gốc hệ trục tọa độ Đề-các vuông góc, nhận $CD$ làm trục hoành $x'Ox$ và $AB$ làm trục tung, với $D(1, 0)$ và $B(0, 1)$. Trong hệ trục tọa độ này, ta có $M(\sin 2\alpha, \sin 2\beta)$, $E(\operatorname{tg}\alpha, 0)$, $F(0, \operatorname{tg}\beta)$. Trung điểm của $[EF]$ là điểm $I\left(\dfrac{1}{2}\operatorname{tg}\alpha,\ \dfrac{1}{2}\operatorname{tg}\beta\right)$. Thế thì dễ thấy rằng:

$$I \in OM \Leftrightarrow \frac{y_M}{y_I} = \frac{x_M}{x_I} \Leftrightarrow \frac{\sin 2\beta}{\operatorname{tg}\beta} = \frac{\sin 2\alpha}{\operatorname{tg}\alpha} \Leftrightarrow \cos^2\beta = \cos^2\alpha \Leftrightarrow \cos\beta = \cos\alpha \Leftrightarrow \beta = \alpha = \frac{\pi}{8} \Leftrightarrow OE = OF.$$

**Nhận xét:** 1) Về cơ bản, bài toán này phù hợp cho cả các bạn học sinh PTCS. 2) Không ít bạn mắc sai lầm tinh vi khi chỉ viết $EF^2 = OE^2 + OF^2 \ge 2OE\cdot OF \Rightarrow EF \ge \sqrt{2OE\cdot OF}$ mà chưa chỉ ra hệ thức ràng buộc $xy + x + y = 1$. 3) Không cần thiết phải sử dụng công cụ giải tích. 4) Nhiều bạn kết luận vội vàng khi mới giải phần a) mà chưa chứng minh sự tương đương. 5) Ngoài các bạn ở trên, các bạn có lời giải tốt: Nguyễn Minh Công (Hà Nội), Vũ Tuấn Anh, Mai Nguyên Dũng (Thái Nguyên), Nguyễn Nhật Huy (Hưng Yên), Nguyễn Kim Sổ (Phú Thọ), Dương Quang Huy (Yên Bái), Lê Quang Nắm (TP Hồ Chí Minh).

*NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/243

**Đề bài:** Một vật có khối lượng $m$ rơi từ độ cao $h$ lên một đĩa cân lò xo có độ cứng $k$ (hình vẽ). Khi dính vào đĩa cân vật $m$ bắt đầu thực hiện dao động điều hòa theo phương thẳng đứng (khối lượng đĩa cân và lò xo nhỏ không đáng kể). Hỏi khi lò xo bị nén một đoạn $\dfrac{3mg}{2k}$ thì vật $m$ đạt vận tốc bao nhiêu?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-l1-243.svg' | relative_url }}" alt="Hình vẽ bài L1/243">
  <figcaption>Hình vẽ bài L1/243</figcaption>
</figure>

**Hướng dẫn giải:**

Áp dụng định luật bảo toàn năng lượng, gọi $v$ là vận tốc của vật khi lò xo bị nén một đoạn $x = \dfrac{3mg}{2k}$:

$$mg(h + x) = \frac{kx^2}{2} + \frac{mv^2}{2},$$

suy ra:

$$v = \sqrt{2gh + \frac{3mg^2}{4k}}.$$

**Nhận xét:** Rất nhiều bạn trên cả nước có lời giải đúng và gọn như: Nguyễn Trung Dũng (Nam Định), Đỗ Thị Hương Thanh (Hải Dương), Nguyễn Văn Sang (Bình Định), Trần Mai Sơn Hà (Quảng Bình), Nguyễn Thanh Tuấn (Thái Bình), Nguyễn Ngọc Tuấn (Phú Thọ), Trần Anh Quân (Yên Bái), Vũ Xuân Bách (Hưng Yên), Lê Hoài Ân (Phú Yên), Trịnh Minh Tuấn (Thanh Hóa), Phạm Quốc Anh (Nghệ An), Võ Như Phương (Quảng Trị), Lê Đình Bình (Đắc Lắc), Nguyễn Văn Thơi (Long An), Trương Văn Hùng (Bến Tre), Phạm Doanh Tuyên (Vĩnh Phú), Trần Văn Anh (Quảng Nam), Phạm Văn Tập (Hải Phòng), Trương Quang Trí (Quảng Ngãi), Thi Trần Anh Tuấn (Trà Vinh), Nguyễn Minh Vũ (Bắc Ninh), Lê Thanh Bình (Ninh Bình), Lê Anh Dũng (Lào Cai), Nguyễn Quang Hưng (Hòa Bình), Lê Doãn Cường (Đà Nẵng).

*MAI ANH*

---

## Bài L2/243

**Đề bài:** Cho mạch điện như hình vẽ: $r = 1\,\Omega;\ R_1 = 8\,\Omega;\ R_2 = 9\,\Omega;\ R_3 = 12\,\Omega$; đèn $6\text{V} - 6\text{W}$. Bỏ qua điện trở của ampe kế A và dây nối. Điều chỉnh $R_b$ để đèn sáng bình thường và đạt công suất tiêu thụ cực đại. Tính $R_b,\ E$ và số chỉ A.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/247/figures/fig-02-l2-243.svg' | relative_url }}" alt="Sơ đồ mạch điện bài L2/243">
  <figcaption>Sơ đồ mạch điện bài L2/243</figcaption>
</figure>

**Hướng dẫn giải:**

Vẽ lại mạch, tính:

$$R_{23b} = R_2 + R_{3b} = \frac{108 + 21R_b}{12 + R_b};$$

nhập điện trở $R_{23b}$ với $(E, r)$ và $R_1$ thành nguồn mới $(E_1, r_1)$, với:

$$r_1 = \frac{(r + R_1)R_{23b}}{r + R_1 + R_{23b}} = \frac{9(108 + 21R_b)}{216 + 30R_b}, \qquad E_1 = r_1 \frac{E}{r + R_1} = \frac{(36 + 7R_b)E}{72 + 10R_b}.$$

Khi đó đèn D là mạch ngoài của $(E_1, r_1)$. Muốn đèn sáng bình thường và đạt công suất tiêu thụ cực đại thì $I_\text{đ} = 1\,\text{A}$ và $r_1 = R_\text{đ} = 6\,\Omega$, suy ra:

$$R_b = 36\,\Omega, \qquad E_1 = \frac{2E}{3}, \qquad U_\text{đ} = \frac{1}{2}E_1 \Rightarrow E = 18\,\text{V}.$$

Ta có:

$$i_2 = \frac{V_{AB}}{R_{23b}} = \frac{1}{3}\,\text{A}, \qquad i_b = i_2 \frac{R_{3b}}{R_b} = \frac{1}{12}\,\text{A}, \qquad i_A = i_\text{đ} + i_b = \frac{13}{12}\,\text{A}.$$

**Nhận xét:** Các em có lời giải đúng: Nguyễn Đức Tiến (Hà Nội), Nguyễn Quốc Huy (Yên Bái), Đặng Thanh Nam (Vĩnh Phúc), Đào Anh Đức (Nghệ An).

*MAI ANH*
