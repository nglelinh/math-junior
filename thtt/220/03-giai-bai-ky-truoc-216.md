---
layout: thtt_article
title: "Giải bài kì trước (Bài T1/216 – Bài T10/216 và L1/216 – L2/216)"
slug: "03-giai-bai-ky-truoc-216"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 220
month: "10"
year: 1995
magazine_pages: "3–8"
pages: "3–8"
lang: vi
permalink: /thtt/220/03-giai-bai-ky-truoc-216/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/photos/giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/216

**Đề bài:** Tìm $6$ chữ số tận cùng của $5^{21}$.

**Lời giải** *(của bạn Nguyễn Anh Tuấn 6T Bỉm Sơn, Thanh Hóa; Nguyễn Trần Phương 9A Nghi Xuân, Nghi Lộc, Nghệ An)*:

Ta có:

$$5^{15} = (125)^5 \equiv (-3)^5 \equiv 13 \pmod{2^6}$$

Vậy $5^{15} = 2^6 k + 13$.

Suy ra $5^{21} = 10^6 k + 13 \cdot 5^6$.

Vậy $6$ chữ số tận cùng của $5^{21}$ là $6$ chữ số tận cùng của $13 \cdot 5^6 = 13 \cdot 15625 = 203125$.

**Nhận xét:** Bài này được rất nhiều bạn tham gia giải và cho đáp số đúng, tuy nhiều bài còn dài dòng. Có hai bạn giải bằng cách "kiên trì" tính trực tiếp $5^{21}$ nhưng lại ra hai kết quả khác nhau ($476837158203125$ và $54964168203125$). Nhiều bạn trên cả nước có lời giải ngắn gọn, tiêu biểu như Trần Long Trọng (Thanh Hóa), Nguyễn Anh Tú (Hà Nội), Vũ Tuấn Anh (Bắc Thái), Đào Mạnh Thắng (Vĩnh Phú), Phạm Thị Vân Giang (Minh Hải), Lương Hữu Khoa Luật (Quảng Ngãi), Lê Hoành Thân (Đắk Lắk)...

*Đặng Hùng Thắng*

---

### Bài T2/216

**Đề bài:** Giải phương trình:

$$(x + 2)^2 + (x + 3)^3 + (x + 4)^4 = 2$$

**Lời giải** *(của Trần Tuấn Anh, 7T, Lê Quý Đôn, Nha Trang, Khánh Hòa)*:

Đặt $y = x + 4$, phương trình trở thành:

$$(y - 2)^2 + (y - 1)^3 + y^4 = 2$$

$$\Leftrightarrow y^2 - 4y + 4 + y^3 - 3y^2 + 3y - 1 + y^4 = 2$$

$$\Leftrightarrow y^4 + y^3 - 2y^2 - y + 1 = 0$$

$$\Leftrightarrow y^4 + y^3 - y^2 - (y^2 + y - 1) = 0$$

$$\Leftrightarrow (y^2 - 1)(y^2 + y - 1) = 0$$

$$\Rightarrow \left[\begin{array}{l} y - 1 = 0 \\ y + 1 = 0 \\ y^2 + y - 1 = 0 \end{array}\right.$$

Giải các phương trình này ta được:

$$y_1 = 1,\quad y_2 = -1,\quad y_3 = \frac{-1 + \sqrt{5}}{2},\quad y_4 = \frac{-1 - \sqrt{5}}{2}$$

Từ đó ta rút ra phương trình có $4$ nghiệm số là:

$$x_1 = -3,\quad x_2 = -5,\quad x_3 = \frac{-9 + \sqrt{5}}{2},\quad x_4 = \frac{-9 - \sqrt{5}}{2}$$

**Nhận xét:** Rất nhiều bạn ở các tỉnh, thành phố trên toàn quốc (Bắc Thái, Hà Bắc, Vĩnh Phú, Hà Tây, Hà Nội, Hải Phòng, Hải Hưng, Thái Bình, Nam Hà, Ninh Bình, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Quảng Trị, Thừa Thiên – Huế, Quảng Nam – Đà Nẵng, Quảng Ngãi, Bình Định, Phú Yên, Đồng Nai, TP. Hồ Chí Minh, Vĩnh Long, Long An, Trà Vinh, Minh Hải, Đắk Lắk...) đã gửi lời giải đúng và trình bày tốt.

*Tố Nguyên*

---

### Bài T3/216

**Đề bài:** Chứng minh bất đẳng thức:

$$\sqrt[4]{1 - a^2} + \sqrt[4]{1 - a} + \sqrt[4]{1 + a} < 3 \quad \text{với } |a| < 1$$

**Lời giải:** Do $|a| < 1$ nên các biểu thức trong các dấu căn đều dương, và các căn thức của chúng đều dương, và ta có thể áp dụng định lí Cô-si để có:

$$\sqrt[4]{1 - a^2} \le \frac{\sqrt{1 + a} + \sqrt{1 - a}}{2}$$

$$\sqrt[4]{1 - a} \le \frac{1 + \sqrt{1 - a}}{2}$$

$$\sqrt[4]{1 + a} \le \frac{1 + \sqrt{1 + a}}{2}$$

Từ đó, ta có:

$$\sqrt[4]{1 - a^2} + \sqrt[4]{1 - a} + \sqrt[4]{1 + a} \le 1 + \sqrt{1 - a} + \sqrt{1 + a}$$

Áp dụng tiếp định lí Cô-si, ta lại có:

$$1 + \sqrt{1 - a} + \sqrt{1 + a} \le 1 + \frac{1 + (1 + a)}{2} + \frac{1 + (1 - a)}{2} = 3$$

(Dấu đẳng thức không xảy ra đồng thời vì $\sqrt{1 + a} = 1$ và $\sqrt{1 - a} = 1$ chỉ xảy ra khi $a = 0$, nhưng khi $a = 0$ thì... chú ý nếu $a = 0$ vế trái bằng $3$; với $a \ne 0$ dấu $<$ nghiêm ngặt xảy ra — nguyên văn ghi "Từ đó, suy ra đpcm").

**Nhận xét:** Có $163$ bài giải, trừ một bài giải sai, còn lại đều giải đúng. Các bạn có lời giải tốt gồm Lê Tự Nhiên (Quảng Nam – Đà Nẵng), Trần Hoài Thương (Hà Tĩnh), Đỗ Đức Hạnh (Hà Nội), Nguyễn Hồng Quang (TP. Hồ Chí Minh), Đoàn Mạnh Hà (Hải Phòng)...

*Đặng Viễn*

---

### Bài T4/216

**Đề bài:** Cho hai tam giác $ABC$ và $A'B'C'$ trong đó $\hat{B} = \hat{B}'$, $\hat{A} + \hat{A}' = 180^\circ$. Chứng minh rằng:

$$(a + b)(a' - b') = c \cdot c'$$

(với $a = BC, b = CA, c = AB, a' = B'C', b' = C'A', c' = A'B'$ và $a' > b'$).

**Lời giải:** Lấy $M$ trên đường thẳng $BC$ sao cho $C$ nằm giữa $B, M$ và $AC = CM$. Lấy $M'$ trên đường thẳng $B'C'$ sao cho $M'$ nằm giữa $B', C'$ và $C'A' = C'M'$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-03-t4-216.svg' | relative_url }}" alt="Hai tam giác ABC mở rộng điểm M và A'B'C' với điểm M'">
  <figcaption>Dựng điểm $M$ trên tia đối của tia $CB$ ($CM = b$) và $M'$ trên đoạn $B'C'$ ($C'M' = b'$)</figcaption>
</figure>

Ta có:

$$\widehat{B'A'M'} = \widehat{A'M'C'} - \widehat{A'B'C'} = \frac{\widehat{B'A'C'} + \widehat{A'B'C'}}{2} - \widehat{A'B'C'}$$

(do $\widehat{A'M'C'} = \widehat{B'A'M'} + \widehat{A'B'C'}$ và $\triangle A'C'M'$ cân tại $C'$ nên $\widehat{A'M'C'} = \dfrac{180^\circ - \hat{C}'}{2} = \dfrac{\hat{A}' + \hat{B}'}{2}$).

Suy ra:

$$\widehat{B'A'M'} = \frac{\hat{A}' - \hat{B}'}{2} = \frac{180^\circ - \hat{A} - \hat{B}}{2} = \frac{\hat{C}}{2} = \widehat{AMB} \quad (\text{do } \hat{A} + \hat{A}' = 180^\circ \text{ và } \triangle ACM \text{ cân})$$

Mặt khác $\hat{B} = \hat{B}'$. Từ đó $\triangle ABM \sim \triangle M'B'A'$.

Suy ra $\dfrac{AB}{M'B'} = \dfrac{BM}{A'B'}$ hay $c \cdot c' = (a' - b')(a + b)$.

**Nhận xét:**
1. Lời giải trên của bạn Nguyễn Thịnh (9T, Phan Bội Châu, Nghệ An).
2. Rất nhiều bạn ở các địa phương trên cả nước (Hải Phòng, Hải Hưng, Vĩnh Phú, Hà Bắc, Thái Bình, Hà Tây, Hà Nội, Nam Hà, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Bình, Thừa Thiên – Huế, Quảng Nam – Đà Nẵng, Bình Định, Quảng Ngãi, Đồng Nai, TP. Hồ Chí Minh, Vĩnh Long, Long An...) cũng có lời giải tốt.

*Vũ Kim Thủy*

---

### Bài T5/216

**Đề bài:** Gọi $(O; R)$, $(I; r_a)$ lần lượt là đường tròn ngoại tiếp và đường tròn bàng tiếp góc $A$ của tam giác $ABC$. Chứng minh rằng:

$$IA \cdot IB \cdot IC = 4R \cdot r_a^2$$

**Lời giải:** Gọi $J$ là tâm đường tròn nội tiếp tam giác $ABC$; $IH, IK$ là các đường vuông góc hạ từ $I$ lần lượt xuống $AB, BC$; $M$ là giao điểm thứ hai của $AI$ với $(O)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-04-t5-216.svg' | relative_url }}" alt="Tam giác ABC với đường tròn ngoại tiếp (O), tâm nội tiếp J và tâm bàng tiếp I">
  <figcaption>Đường tròn ngoại tiếp $(O)$, đường kính $BOB'$, tâm nội tiếp $J$ và tâm bàng tiếp $I$</figcaption>
</figure>

Ta có $\widehat{IBJ} = \widehat{ICJ} = 90^\circ$ (góc tạo bởi các phân giác của hai góc kề bù). Ta có:

$$\hat{I}_1 = \hat{B}_1 - \hat{A}_1 = \frac{\widehat{CBH}}{2} - \hat{A}_1 = \frac{180^\circ - \hat{A} - \hat{C}}{2} - \hat{A}_1 = 90^\circ - \frac{\hat{C}}{2} = 90^\circ - \hat{C}_1 = \hat{I}_2$$

Hơn nữa $\widehat{IBJ} = 90^\circ = \widehat{IKC}$, nên $\triangle IBJ \sim \triangle IKC$, và ta có $\dfrac{IB}{IK} = \dfrac{IJ}{IC}$, hay

$$IB \cdot IC = IK \cdot IJ = IJ \cdot r_a \tag{1}$$

Mặt khác, trong tam giác $MBJ$, ta lại có $\widehat{JBM} = \dfrac{\hat{B}}{2} + \dfrac{\hat{A}}{2}$ và $\widehat{JMB} = \hat{C}$ nên còn lại

$$\widehat{BJM} = 180^\circ - \left(\hat{C} + \frac{\hat{B}}{2} + \frac{\hat{A}}{2}\right) = \frac{\hat{B}}{2} + \frac{\hat{A}}{2} = \widehat{JBM}$$

nên $\triangle MBJ$ cân đỉnh $M$. Như trên, $\widehat{JBI} = 90^\circ$ nên $\hat{B}_2 = 90^\circ - \widehat{JBM} = 90^\circ - \widehat{BJM} = \hat{I}_1$ và $\triangle MBI$ cân đỉnh $M$. Suy ra $MI = MJ = MB$ hay $IJ = 2MJ = 2MB$.

Kẻ đường kính $BOB'$, ta có: $\widehat{MB'B} = \hat{A}_1$ và $\widehat{BMB'} = 90^\circ$, nên $\triangle MBB' \sim \triangle HIA$, suy ra $\dfrac{IA}{BB'} = \dfrac{MB}{HI}$ hay $IA \cdot HI = BB' \cdot MB$. Vậy:

$$IA \cdot r_a = 2R \cdot \frac{IJ}{2} \tag{2}$$

Kết hợp $(1)$ với $(2)$, ta có $IA \cdot IB \cdot IC = 4R \cdot r_a^2$ (đpcm).

**Nhận xét:** Có $58$ bài giải, tất cả đều giải đúng. Một số không ít bạn dùng các công thức lượng giác chưa được trình bày ở THCS. Các bạn có lời giải tốt gồm Nguyễn Minh Học (Bình Định), Nguyễn Anh Tú (Hà Nội), Vũ Thanh Tùng (Thái Bình)...

*Đặng Viễn*

---

### Bài T6/216

**Đề bài:** Cho $p$ là một số nguyên tố. Chứng minh rằng số $5^p - 2^p$ không thể biểu diễn dưới dạng $a^m$ trong đó $a, m$ là các số tự nhiên và $m > 1$.

**Lời giải** *(của bạn Đàm Khánh Hòa 10T, Phú Yên và Phạm Thế Hùng 6CT Nghĩa Tân, Hà Nội)*:

Với $p = 2, 3$ thử trực tiếp ta có khẳng định đúng.

Xét $p > 3$. Giả sử $5^p - 2^p = a^m$. Ta có:

$$5^p - 2^p = 3\left(5^{p-1} + 5^{p-2}\cdot 2 + \dots + 2^{p-1}\right) = 3B$$

Ta có $5 \equiv -1 \pmod{3}$ và $2 \equiv -1 \pmod{3}$.

Vậy $5^{p-1-i} 2^i \equiv (-1)^{p-1-i} (-1)^i = (-1)^{p-1} = 1 \pmod{3}$ (với mọi $i = 0, 1, 2, \dots, p-1$) do $p - 1$ chẵn.

Vậy $B \equiv p \pmod{3}$.

Vì $a^m = 3B \Rightarrow a \;\vdots\; 3$. Vì $m > 1 \Rightarrow a^m \;\vdots\; 9 \Rightarrow B \;\vdots\; 3 \Rightarrow p \;\vdots\; 3$, vô lí vì $p$ nguyên tố ($p > 3$).

**Nhận xét:** Nhiều bạn tham gia giải và giải tốt bài này, trong đó có Đỗ Minh Châu (Hà Nội), Nguyễn Thanh Hoài, Trần Long Trọng (Thanh Hóa), Nguyễn Khánh Quỳnh (Nghệ An), Nguyễn Huyền Trang (Hà Nội), Lê Anh Minh (Quảng Ngãi), Hà Ngọc Thành (Vĩnh Phú), Nguyễn Lê Dung (Hà Bắc), Đặng Hồng Toan (Thái Bình)...

*Đặng Hùng Thắng*

---

### Bài T7/216

**Đề bài:** Tìm số thực $k$ lớn nhất sao cho

$$a^3 + b^3 + c^3 + kabc \ge \frac{1}{9} + \frac{k}{27} \quad (*)$$

với mọi $a, b, c \ge 0$ thỏa mãn điều kiện $a + b + c = 1$.

**Lời giải:** Chọn $a = b = \dfrac{1}{2}$, $c = 0$ thì từ $(*)$ ta được $k \le \dfrac{15}{4}$. Ta chứng minh $k$ lớn nhất bằng $\dfrac{15}{4}$, hay:

$$a^3 + b^3 + c^3 + \frac{15}{4}abc \ge \frac{1}{9} + \frac{15}{4 \cdot 27} = \frac{1}{4} \tag{1}$$

Vì $a, b, c \ge 0$ nên trong ba số $a + b - c$, $b + c - a$, $c + a - b$ có nhiều nhất $1$ số $< 0$ (vì tổng của $2$ số tùy ý trong $3$ số đó đều $\ge 0$).

- Nếu $(a + b - c)(b + c - a)(c + a - b) \le 0$ thì hiển nhiên $(a + b - c)(b + c - a)(c + a - b) \le abc$.
- Xét trường hợp cả $3$ số $a + b - c$, $b + c - a$ và $c + a - b$ đều dương. Khi đó:

$$(a + b - c)^2(b + c - a)^2(c + a - b)^2 = \bigl[(a + b - c)(b + c - a)\bigr]\bigl[(b + c - a)(c + a - b)\bigr]\bigl[(c + a - b)(a + b - c)\bigr]$$

$$= \bigl[b^2 - (a - c)^2\bigr]\bigl[c^2 - (a - b)^2\bigr]\bigl[a^2 - (b - c)^2\bigr] \le b^2 c^2 a^2$$

hay

$$(a + b - c)(b + c - a)(c + a - b) \le abc \tag{2}$$

Như vậy $(2)$ luôn luôn đúng trong mọi trường hợp.

Ta có:

$$(2) \Leftrightarrow (1 - 2a)(1 - 2b)(1 - 2c) \le abc$$

$$\Leftrightarrow 1 - 2(a + b + c) + 4(ab + bc + ca) - 9abc \le 0$$

$$\Leftrightarrow \frac{3}{4} - 3(ab + bc + ca) + \frac{27}{4}abc \ge 0$$

$$\Leftrightarrow (a + b + c)^2 - 3(ab + bc + ca) + \frac{27}{4}abc \ge \frac{1}{4}$$

$$\Leftrightarrow (a + b + c)(a^2 + b^2 + c^2 - ab - bc - ca) + \frac{27}{4}abc \ge \frac{1}{4}$$

$$\Leftrightarrow a^3 + b^3 + c^3 + \frac{15}{4}abc \ge \frac{1}{4}, \quad \text{đpcm.}$$

**Nhận xét:** Có rất nhiều cách giải khác bằng cách sử dụng đạo hàm và các phép biến đổi tương đương. Tuy nhiên, rất nhiều bạn giải sai do dựa trên nhận xét vội vàng về tính đối xứng của biểu thức. Nhiều bạn trên cả nước có lời giải tốt như Nguyễn Minh Phương (Vĩnh Phú), Nguyễn Quang Nguyên (Hà Tây), Trần Nguyên Ngọc, Lê Tuấn Anh (ĐHTH Hà Nội), Phạm Đình Trường, Ngô Đức Duy (Hải Phòng), Đỗ Ngọc Anh (Nam Hà), Nguyễn Hồng Chung (Nghệ An), Cao Thế Anh, Đoàn Xuân Vinh, Nguyễn Thị Hải Yến (Quốc học Huế)...

*Nguyễn Văn Mậu*

---

### Bài T8/216

**Đề bài:** Cho dãy số $\{x_n\}$ thỏa mãn $x_1 = 1$ và $(n + 1)(x_{n+1} - x_n) \ge 1 + x_n$ với mọi $n \ge 1$ ($n \in \mathbb{N}$). Chứng minh rằng dãy số $\{x_n\}$ không bị chặn.

**Lời giải:** Từ giả thiết của bài ra dễ dàng có:

$$x_{n+1} \ge x_n + \frac{1 + x_n}{n + 1} \quad \forall n \in \mathbb{N}^* \tag{1}$$

Bằng quy nạp theo $n$ ta sẽ chứng minh:

$$x_n \ge n \quad \forall n \in \mathbb{N}^* \tag{2}$$

- Với $n = 1$ có $x_1 = 1$ và do đó $(2)$ đúng với $n = 1$.
- Giả sử đã có $(2)$ với $n = k \ge 1$. Xét $n = k + 1$, theo $(1)$ ta có:

$$x_{k+1} \ge x_k + \frac{1 + x_k}{k + 1} \ge k + \frac{1 + k}{k + 1} = k + 1$$

Như vậy, ta cũng có $(2)$ với $n = k + 1$. Và do đó, theo nguyên lí quy nạp, ta có $(2)$ với mọi $n \in \mathbb{N}^*$. Từ đây suy ra dãy $\{x_n\}$ không bị chặn trên và vì thế dãy $\{x_n\}$ là dãy không bị chặn. (Đpcm).

**Nhận xét:**
1. Đại đa số các bạn gửi lời giải tới Tòa soạn đã giải bài toán theo cách trên (nhiều bạn cả cấp THCS và THPT trên cả nước trình bày rất tốt).
2. Một số bạn tỏ ra chưa nắm vững các kiến thức cơ bản về dãy số và giới hạn. Chẳng hạn, một số bạn sau khi mới chỉ chứng minh được $\{x_n\}$ là dãy tăng đã vội kết luận $\{x_n\}$ là dãy không bị chặn! Một số bạn khác, xuất phát từ $(n + 1)x_{n+1} \ge 1 + (n + 2)x_n$ đã suy ra $\lim_{n\to\infty}[(n+1)x_{n+1}] \ge \lim_{n\to\infty}[1 + (n+2)x_n]$ mà không hề cân nhắc tới sự tồn tại của các giới hạn nói trên. Có bạn còn cho rằng $\lim_{n\to\infty}[(n+1)x_{n+1}] = (n+1)\lim_{n\to\infty} x_{n+1}$!
3. Có một bạn đã cho rằng kết luận của đề ra là không đúng, và đề nghị phải sửa kết luận của đề bài thành "Chứng minh rằng $\{x_n\}$ không bị chặn trên" (?!).
4. Bạn **Nguyễn Huyền Trang** (10CT ĐHTH Hà Nội) đã nêu ra bài toán tổng quát sau: *"Cho các số dương $a, b, \alpha, \beta$. Cho dãy $\{x_n\}$ thỏa mãn $x_1 = \alpha$ và $(an + b)(x_{n+1} - x_n) \ge \beta + x_n$. Chứng minh rằng dãy $\{x_n\}$ không bị chặn."*

*Nguyễn Khắc Minh*

---

### Bài T9/216

**Đề bài:** Giả sử $M$ là một điểm bất kì nằm trong một tứ diện gần đều $ABCD$. Hạ $MM_1, MM_2, MM_3$ và $MM_4$ lần lượt vuông góc với các mặt $BCD, CDA, DAB$ và $ABC$. Gọi $r$ và $\rho$ lần lượt là bán kính mặt cầu nội tiếp và bán kính đường tròn ngoại tiếp mỗi mặt của tứ diện này, chứng minh các bất đẳng thức sau đây:

a) $MM_1^2 + MM_2^2 + MM_3^2 + MM_4^2 \ge 4\rho^2 \cos A \cos B \cos C$

b) $\dfrac{r}{\rho} \le \dfrac{\sqrt{2}}{4}$

**Lời giải** *(của nhiều bạn)*:

a) Vì $ABCD$ là một tứ diện gần đều (các mặt bằng nhau) nên các cạnh đối diện bằng nhau: $BC = DA = a$, $CA = DB = b$, $AB = DC = c$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-05-t9-216.svg' | relative_url }}" alt="Tứ diện gần đều ABCD với điểm M bên trong và các đoạn vuông góc MM1, MM2, MM3, MM4">
  <figcaption>Tứ diện gần đều $ABCD$ với đường cao $DH = h$ và các khoảng cách $MM_i$</figcaption>
</figure>

Sử dụng phương pháp thể tích, dễ dàng suy ra:

- Các đường cao (hạ từ các đỉnh) bằng nhau, kí hiệu là $h$;
- $MM_1 + MM_2 + MM_3 + MM_4 = h = \dfrac{3V}{S} \tag{1}$

trong đó $V$ là thể tích tứ diện, $S$ là diện tích mỗi mặt của nó. Dựng hình hộp ngoại tiếp tứ diện đã cho, hình hộp này là một hình hộp chữ nhật, từ đó dễ dàng tìm được thể tích $V$ của tứ diện gần đều $ABCD$ theo độ dài $a, b, c$ của các cạnh:

$$V = \frac{1}{12}\sqrt{2(b^2 + c^2 - a^2)(c^2 + a^2 - b^2)(a^2 + b^2 - c^2)}$$

hay là:

$$V = \frac{1}{3}abc\sqrt{\cos A \cos B \cos C} \tag{2}$$

trong đó $A, B$ và $C$ là các góc của tam giác $ABC$.

Lại vì $S = \dfrac{1}{2}bc\sin A = \dfrac{abc}{4\rho} \tag{3}$

Từ $(1)$, $(2)$ và $(3)$, ta được:

$$\sum_{i=1}^{4} MM_i = h = 4\rho\sqrt{\cos A \cos B \cos C} \tag{4}$$

Sử dụng bất đẳng thức Bunhiacốpski, ta được:

$$h^2 = (MM_1 + MM_2 + MM_3 + MM_4)^2 \le 4(MM_1^2 + MM_2^2 + MM_3^2 + MM_4^2) \tag{5}$$

Từ $(4)$ và $(5)$ ta được bất đẳng thức a) cần chứng minh:

$$\sum_{i=1}^{4} MM_i^2 \ge 4\rho^2 \cos A \cos B \cos C$$

Dấu đẳng thức đạt được khi và chỉ khi $MM_1 = MM_2 = MM_3 = MM_4$, nghĩa là $M \equiv I$ (tâm mặt cầu nội tiếp tứ diện, cũng là tâm $O$ mặt cầu ngoại tiếp và trọng tâm $G$ của tứ diện).

b) Theo a), khi $M \equiv I$, ta được $4r^2 = 4\rho^2 \cos A \cos B \cos C$ hay là:

$$r = \rho\sqrt{\cos A \cos B \cos C} \tag{6}$$

Mặt khác, vì $A, B$ và $C$ là các góc của một tam giác nên ta có bất đẳng thức (hãy chứng minh):

$$\cos A \cos B \cos C \le \frac{1}{8} \tag{7}$$

(Có thể chứng minh bất đẳng thức này từ bất đẳng thức quen thuộc $\cos A + \cos B + \cos C \le \dfrac{3}{2}$).

Từ đó suy ra bất đẳng thức b) cần chứng minh:

$$\frac{r}{\rho} \le \frac{\sqrt{2}}{4}$$

Dấu đẳng thức đạt được khi và chỉ khi $\hat{A} = \hat{B} = \hat{C}$, nghĩa là $ABCD$ là một tứ diện đều.

**Nhận xét:**
1. Các bạn tham gia giải bài toán này đều giải đúng, trừ $1$ bạn chưa chỉ ra được khi nào thì các BĐT (a) cũng như (b) trở thành đẳng thức. Nên nhớ rằng để giải được câu b), phải giải được trọn vẹn câu a) vì phải xuất phát từ đẳng thức $(6)$ và sử dụng bất đẳng thức $(7)$ mới chứng minh được BĐT (b).
2. Đây là một bài toán chứng minh bất đẳng thức dựa trên tính toán, đòi hỏi phải biết sử dụng phương pháp thể tích để tính được chiều cao của một tứ diện gần đều theo độ dài các cạnh của nó. Ngoài ra, kiến thức đại số được sử dụng chỉ là bất đẳng thức Bunhiacốpski hoặc bất đẳng thức Côsi quen thuộc.

*Nguyễn Đăng Phát*

---

### Bài T10/216

**Đề bài:** Giả sử $P$ là một điểm tùy ý nằm trong tam giác $ABC$ và $\alpha, \beta, \gamma$ là độ lớn các góc của tam giác đó. Kí hiệu $R_1, R_2, R_3$ là khoảng cách từ điểm $P$ đến các đỉnh và $r_1, r_2, r_3$ là khoảng cách từ $P$ đến các cạnh của tam giác $ABC$. Chứng minh bất đẳng thức:

$$R_1^2 \sin^2\alpha + R_2^2 \sin^2\beta + R_3^2 \sin^2\gamma \le 3(r_1^2 + r_2^2 + r_3^2) \quad (*)$$

Khi nào đạt được dấu đẳng thức?

**Lời giải:** Gọi $A', B'$ và $C'$ là hình chiếu (vuông góc) của điểm $P$ lần lượt trên các cạnh $BC = a$, $CA = b$ và $AB = c$; thế thì $PA' = r_1$, $PB' = r_2$, $PC' = r_3$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-06-t10-216.svg' | relative_url }}" alt="Tam giác ABC với điểm P, tam giác hình chiếu A'B'C' và trọng tâm G">
  <figcaption>Tam giác $ABC$, hình chiếu $A', B', C'$ của $P$ lên các cạnh và trọng tâm $G$</figcaption>
</figure>

Vì $PA = R_1$ là đường kính của đường tròn ngoại tiếp tam giác $AB'C'$ nên ta có $B'C' = R_1 \sin\alpha$. Chứng minh tương tự: $C'A' = R_2 \sin\beta$ và $A'B' = R_3 \sin\gamma$. Vậy bất đẳng thức cần chứng minh được viết lại như sau:

$$B'C'^2 + C'A'^2 + A'B'^2 \le 3(PA'^2 + PB'^2 + PC'^2) \tag{1}$$

Thật vậy, ta có:

$$\overrightarrow{B'C'}^2 + \overrightarrow{C'A'}^2 + \overrightarrow{A'B'}^2 = (\overrightarrow{PC'} - \overrightarrow{PB'})^2 + (\overrightarrow{PA'} - \overrightarrow{PC'})^2 + (\overrightarrow{PB'} - \overrightarrow{PA'})^2$$

$$= 2(\overrightarrow{PA'}^2 + \overrightarrow{PB'}^2 + \overrightarrow{PC'}^2) - 2\overrightarrow{PB'}\cdot\overrightarrow{PC'} - 2\overrightarrow{PC'}\cdot\overrightarrow{PA'} - 2\overrightarrow{PA'}\cdot\overrightarrow{PB'}$$

$$= 3(PA'^2 + PB'^2 + PC'^2) - (\overrightarrow{PA'} + \overrightarrow{PB'} + \overrightarrow{PC'})^2$$

Do đó:

$$B'C'^2 + C'A'^2 + A'B'^2 = 3(PA'^2 + PB'^2 + PC'^2) - (\overrightarrow{PA'} + \overrightarrow{PB'} + \overrightarrow{PC'})^2 \tag{2}$$

Từ $(2)$ ta suy ra ngay $(1)$, đồng thời:

$$B'C'^2 + C'A'^2 + A'B'^2 = 3(PA'^2 + PB'^2 + PC'^2) \Leftrightarrow \overrightarrow{PA'} + \overrightarrow{PB'} + \overrightarrow{PC'} = \vec{0} \tag{3}$$

$$\Leftrightarrow P \equiv G' \quad (\text{trọng tâm tam giác } A'B'C')$$

Nhưng $P \equiv G' \Leftrightarrow S(\triangle PB'C') = S(\triangle PC'A') = S(\triangle PA'B') = \dfrac{1}{3}S(\triangle A'B'C')$

$$\Leftrightarrow \frac{r_1}{\sin\alpha} = \frac{r_2}{\sin\beta} = \frac{r_3}{\sin\gamma} \Leftrightarrow r_1 : r_2 : r_3 = a : b : c \tag{4}$$

Mặt khác, nếu gọi $d_1, d_2, d_3$ là khoảng cách từ trọng tâm $G$ của tam giác $ABC$ lần lượt đến các cạnh $BC, CA$ và $AB$, ta có ngay hệ thức:

$$a d_1 = b d_2 = c d_3 = \frac{2}{3}S(\triangle ABC)$$

và do đó:

$$d_1 : d_2 : d_3 = \frac{1}{a} : \frac{1}{b} : \frac{1}{c} \tag{5}$$

Từ $(4)$ và $(5)$ dễ dàng suy ra $\widehat{BAG'} = \widehat{CAG}$, $\widehat{CBG'} = \widehat{ABG}$ và $\widehat{ACG'} = \widehat{BCG}$, nghĩa là $AG'$ đối xứng với $AG$, $BG'$ đối xứng với $BG$ và $CG'$ đối xứng với $CG$ lần lượt qua phân giác các góc $A, B$ và $C$ của tam giác $ABC$. Vậy $G'$ là điểm đồng quy của ba đường đối trung (*điểm Lemoine* hay còn gọi là *điểm đối trọng tâm*) của tam giác $ABC$ $(6)$.

**Nhận xét:**
1. Đa số các bạn biết sử dụng định lí hàm sin, do đó đưa ngay vế trái của BĐT $(*)$ về dạng $B'C'^2 + C'A'^2 + A'B'^2$. Tuy nhiên, chỉ có rất ít bạn biết sử dụng véctơ để tính tổng trên, như Ngô Đức Duy, Phạm Đình Trường (Hải Phòng), Nguyễn Danh Ngọc (Vinh), Thái Minh Hoàng (Vĩnh Long), Trần Nguyên Ngọc (Hà Nội), Nguyễn Quang Hải (Vĩnh Phú)...
2. Nhiều bạn không sử dụng véctơ, nhưng biết sử dụng công thức Lépnít: $PA'^2 + PB'^2 + PC'^2 = G'A'^2 + G'B'^2 + G'C'^2 + 3G'P^2 = \dfrac{1}{3}(B'C'^2 + C'A'^2 + A'B'^2) + 3G'P^2$ từ đó suy ra $(1)$ và $(3)$. Theo hướng này, bạn Viên Ngọc Quang, Trịnh Hữu Trung, Đỗ Cao Trung (Thanh Hóa) có lời giải tốt; riêng bạn Viên Ngọc Quang còn chứng minh được kết luận $(6)$.
3. Đại đa số các bạn áp dụng định lí hàm số côsin vào các tam giác $PB'C', PC'A'$ và $PA'B'$, chứng minh rằng:

$$R_1^2\sin^2\alpha + R_2^2\sin^2\beta + R_3^2\sin^2\gamma = B'C'^2 + C'A'^2 + A'B'^2 = 2(r_1^2 + r_2^2 + r_3^2) + 2(r_2 r_3\cos\alpha + r_3 r_1\cos\beta + r_1 r_2\cos\gamma)$$

rồi biến đổi:

$$2(r_2 r_3\cos\alpha + r_3 r_1\cos\beta + r_1 r_2\cos\gamma) = r_1^2 + r_2^2 + r_3^2 - (r_1\sin\beta - r_2\sin\alpha)^2 - (r_2\cos\alpha + r_1\cos\beta - r_3)^2 \le r_1^2 + r_2^2 + r_3^2$$

Từ đó được $(*)$. Tuy nhiên, nhiều bạn không chứng minh được $(4)$ hoặc chứng minh không chặt chẽ.
4. Đáng tiếc, cũng còn nhiều bạn không giải được phần cuối của bài toán hoặc giải sai.

*Nguyễn Đăng Phát*

---

### Bài L1/216

**Đề bài:** Cho mạch điện như hình vẽ: $e_1 = 10\text{ V}$; $r_1 = 0$, $e_2 = 5\text{ V}$; $r_2 = \dfrac{2}{5}R$. Bỏ qua giá trị điện trở các dây nối và khóa $K$. Khi $K$ đóng $A_2$ chỉ $0{,}5\text{ A}$.

1. Xác định số chỉ của $A_1$ khi $K$ đóng.
2. Xác định số chỉ của $A_1$ và $A_2$ khi $K$ mở.

Biết rằng hai ampe kế $A_1$ và $A_2$ có điện trở $R_A$ như nhau, và $R$ và $R_A$ có giá trị nguyên dương.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/220/figures/fig-07-l1-216.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L1/216">
  <figcaption>Sơ đồ mạch điện Bài L1/216</figcaption>
</figure>

**Hướng dẫn giải:** Với mỗi trường hợp, vẽ lại sơ đồ và áp dụng định luật Ôm, suy ra:

- Khi $K$ đóng: tìm được phương trình $150 = 12R_A + 19R$, rút ra $R_A = 3\,\Omega$, $R = 6\,\Omega$ và từ đó $i_{A_1} = \dfrac{10}{3}\text{ A}$.
- Khi $K$ mở, áp dụng định luật Ôm suy ra:

$$i_{A_1} = \frac{65}{387} \approx 0{,}17\text{ A} \quad \text{và} \quad i_{A_2} = \frac{365}{387} \approx 0{,}94\text{ A}$$

**Nhận xét:** Có $2$ em có lời giải đúng và gọn: Võ Đình Hiếu (11 Lí, PTTH Đào Duy Từ, Đồng Hới, Quảng Bình) và Nguyễn Kiều Cương ($B_0$ 11B Đại học Tổng hợp Hà Nội).

*MT*

---

### Bài L2/216

**Đề bài:** Sức cản không khí tỉ lệ với vận tốc của một vật theo hệ số $k$. Một vật rơi từ độ cao $h$ xuống mất thời gian là $t_0$. Người ta nhận thấy cũng vật ấy nhưng được ném lên độ cao $h$ với vận tốc $v_0$ thì cũng mất thời gian là $t_0$. Chứng minh rằng $t_0$ và $v_0$ liên hệ với nhau mà không phụ thuộc vào $h$.

**Hướng dẫn giải:** Lúc xuống, áp dụng định luật Niutơn $kv - mg = m\dfrac{dv}{dt}$, rút ra:

$$kh = mg\left(\frac{m}{k}e^{-\frac{kt_0}{m}} + t_0 - \frac{m}{k}\right) \tag{A}$$

*(chú thích: lấy chiều dương hướng xuống nên $mg - kv = m\frac{dv}{dt}$ cho $kh = mg\left(t_0 - \frac{m}{k} + \frac{m}{k}e^{-\frac{kt_0}{m}}\right)$; nguyên bản in $kh = mg\left(\frac{m}{k}e^{\frac{kt_0}{m}} - t_0 - \frac{m}{k}\right)$)*

Trường hợp ném lên: $-kv - mg = m\dfrac{dv}{dt}$, rút ra:

$$kh = -(kv_0 + mg)\frac{m}{k}e^{-\frac{kt_0}{m}} - mgt_0 + (kv_0 + mg)\frac{m}{k} \tag{B}$$

Từ $(A)$ và $(B)$ suy ra:

$$kv_0 + 2mg = kv_0 e^{-\frac{kt_0}{m}} + mg\left(e^{\frac{kt_0}{m}} + e^{-\frac{kt_0}{m}}\right)$$

**Nhận xét:** Vì phải vận dụng phép lấy tích phân nên các em đều lúng túng trong việc giải bài toán.

*OK*
