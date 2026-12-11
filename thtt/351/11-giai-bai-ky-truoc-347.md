---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 347)"
slug: "11-giai-bai-ky-truoc-347"
section: "Giải bài kì trước"
author: "Ban biên tập THTT"
issue: 351
month: "09"
year: 2006
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/351/11-giai-bai-ky-truoc-347/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kỳ trước">
</figure>

## Bài T1/347

*So sánh $\dfrac{5}{8}$ và $\left(\dfrac{389}{401}\right)^{10}$.*

**Lời giải.** Trước hết ta chứng minh tính chất sau: Với các số $a, b, m$ thỏa mãn $0 < a < b$ và $0 < m < b$ thì ta có $\dfrac{a}{b} > \dfrac{a-m}{b-m}$.

Thực vậy,

$$\frac{a}{b} - \frac{a-m}{b-m} = \frac{a(b-m) - b(a-m)}{b(b-m)} = \frac{m(b-a)}{b(b-m)} > 0.$$

Với $m = 1$ ta có $\dfrac{389}{401} > \dfrac{388}{400} = \dfrac{97}{100}$.

Chọn $m = 3$ và áp dụng liên tiếp tính chất trên ta được:

$$\left(\frac{389}{401}\right)^{10} > \left(\frac{97}{100}\right)^{10} > \frac{97}{100} \cdot \frac{94}{97} \cdot \frac{91}{94} \cdot \frac{88}{91} \cdot \frac{85}{88} \cdot \frac{82}{85} \cdot \frac{79}{82} \cdot \frac{76}{79} \cdot \frac{73}{76} \cdot \frac{70}{73} = \frac{7}{10}.$$

Vì $7 \cdot 8 > 10 \cdot 5$ nên $\left(\dfrac{389}{401}\right)^{10} > \dfrac{7}{10} > \dfrac{5}{8}$. $\square$

*Nhận xét.* Lời giải trên cho ta kết quả tốt hơn ở đề bài; một số bạn lấy $m = 12 = 401 - 389$ hoặc $m = 5$ để có $\dfrac{389}{401} > \dfrac{384}{396} = \dfrac{32}{33}$ rồi lấy $m = 1$, áp dụng liên tiếp tính chất trên cũng dẫn đến đpcm. *(Tuyên dương 5 bạn có lời giải đơn giản từ Phú Thọ, Vĩnh Phúc, Nghệ An — Việt Hải).*

## Bài T2/347

*Cho tam giác $ABC$. Các điểm $E, F$ theo thứ tự nằm trên các cạnh $AC, AB$ sao cho $\widehat{ABE} = \dfrac{1}{3}\widehat{ABC}$, $\widehat{ACF} = \dfrac{1}{3}\widehat{ACB}$. Gọi $O$ là giao điểm của $BE$ và $CF$. Giả sử $OE = OF$. Chứng minh rằng $AB = AC$ hoặc $\widehat{BAC} = 90^\circ$.*

**Lời giải.** Không mất tính tổng quát, giả sử $OB \ge OC$.

- **Trường hợp 1** *(h. 1).* Nếu $OB = OC$ thì tam giác $BOC$ cân tại $O$. Suy ra $\widehat{OBC} = \widehat{OCB} \Leftrightarrow \dfrac{2}{3}\widehat{ABC} = \dfrac{2}{3}\widehat{ACB} \Leftrightarrow \widehat{ABC} = \widehat{ACB}$. Vậy tam giác $ABC$ cân tại $A$, do đó $AB = AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t2-347-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài T2/347 trường hợp OB = OC">
  <figcaption>Bài T2/347 — Hình 1</figcaption>
</figure>

- **Trường hợp 2** *(h. 2).* Nếu $OB > OC$ thì lấy điểm $D$ trên $OB$ sao cho $OD = OC$ ($D$ thuộc đoạn $OB$). Gọi $I$ là giao điểm của các đường phân giác trong tam giác $OBC$. Nối $D$ với $I$, $D$ với $F$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t2-347-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài T2/347 trường hợp OB lớn hơn OC">
  <figcaption>Bài T2/347 — Hình 2</figcaption>
</figure>

Ta có:

$$\widehat{ECO} = \widehat{OCI} = \widehat{ICB} = \frac{\widehat{ACB}}{3}, \qquad \widehat{FBO} = \widehat{OBI} = \widehat{IBC} = \frac{\widehat{ABC}}{3} \qquad (1)$$

$$\widehat{IOB} = \widehat{IOC}. \qquad (2)$$

Dễ thấy $\triangle OFD = \triangle OEC$ và $\triangle OIC = \triangle OID$ (c.g.c). Suy ra $\widehat{FDO} = \widehat{ECO}$ $(3)$ và $\widehat{OCI} = \widehat{ODI}$ $(4)$. Từ $(1), (3)$ và $(4)$ suy ra $\widehat{FDO} = \widehat{ODI}$, do đó $\widehat{IDB} = \widehat{FDB}$.

Khi đó $\triangle IDB = \triangle FDB$ (g.c.g) nên $ID = FD$; suy ra $\triangle ODI = \triangle ODF$ (c.g.c), do đó $\widehat{FOD} = \widehat{IOD}$ $(5)$.

Từ $(2)$ và $(5)$ suy ra $\widehat{IOC} = \widehat{IOD} = \widehat{FOD} = 60^\circ$. Từ đó ta có:

$$\widehat{BOC} = \widehat{IOD} + \widehat{IOC} = 120^\circ \Rightarrow \widehat{OCB} + \widehat{OBC} = 180^\circ - 120^\circ = 60^\circ$$

$$\Rightarrow \frac{2}{3}(\widehat{ACB} + \widehat{ABC}) = 60^\circ \Rightarrow \widehat{ACB} + \widehat{ABC} = 90^\circ \Rightarrow \widehat{BAC} = 90^\circ.$$

Vậy, nếu $OE = OF$ thì $AB = AC$ hoặc $\widehat{BAC} = 90^\circ$. $\square$

*(Nhận xét & tuyên dương các bạn có lời giải tốt từ Vĩnh Phúc, Nghệ An, Hà Nội, Hà Tây — Phạm Thị Bạch Ngọc).*

## Bài T3/347

*Tìm nghiệm nguyên của hệ phương trình*

$$\begin{cases} 4x^3 + y^2 = 16 \\ z^2 + yz = 3. \end{cases}$$

**Lời giải.** Phương trình thứ nhất có thể viết thành

$$x^3 = \frac{16 - y^2}{4}. \qquad (1)$$

Phương trình thứ hai có thể viết thành

$$z(z + y) = 3. \qquad (2)$$

Vì $z$ và $(z + y)$ là các số nguyên nên từ $(2)$, suy ra chúng đều là ước của $3$. Do đó giá trị của $z$ chỉ có thể là: $-1, 1, -3, 3$. Ta được bốn trường hợp sau:
- $z = -1$: $(2) \Rightarrow z + y = -3 \Rightarrow y = -2$.
- $z = 1$: $(2) \Rightarrow z + y = 3 \Rightarrow y = 2$.
- $z = -3$: $(2) \Rightarrow z + y = -1 \Rightarrow y = 2$.
- $z = 3$: $(2) \Rightarrow z + y = 1 \Rightarrow y = -2$.

Trong cả bốn trường hợp trên, ta đều có $y^2 = 4$. Thay vào $(1)$, ta được $x^3 = 3 \Rightarrow x = \sqrt[3]{3}$ không phải là số nguyên. Vậy hệ phương trình đã cho không có nghiệm nguyên. $\square$

*(Tuyên dương nhiều bạn có lời giải tốt trên cả nước — Nguyễn Anh Dũng).*

## Bài T4/347

*Xét các phương trình bậc hai $ax^2 + bx + c = 0$ có hai nghiệm thuộc $[0; 2]$. Tìm giá trị lớn nhất của biểu thức*

$$P = \frac{8a^2 - 6ab + b^2}{4a^2 - 2ab + ac}.$$

**Lời giải.** Gọi $x_1, x_2$ là hai nghiệm của phương trình đã cho. Theo định lí Viète ta có $x_1 + x_2 = -\dfrac{b}{a}$, $x_1x_2 = \dfrac{c}{a}$. Khi đó (vì $a \ne 0$):

$$P = \frac{8a^2 - 6ab + b^2}{4a^2 - 2ab + ac} = \frac{8 - 6\dfrac{b}{a} + \left(\dfrac{b}{a}\right)^2}{4 - 2\dfrac{b}{a} + \dfrac{c}{a}} = \frac{8 + 6(x_1 + x_2) + (x_1 + x_2)^2}{4 + 2(x_1 + x_2) + x_1x_2}.$$

Giả sử $0 \le x_1 \le x_2 \le 2$. Ta có $x_1^2 \le x_1x_2$ và $x_2^2 \le 4 \Rightarrow x_1^2 + x_2^2 \le x_1x_2 + 4 \Rightarrow (x_1 + x_2)^2 \le 3x_1x_2 + 4$. Do đó:

$$P \le \frac{8 + 6(x_1 + x_2) + 3x_1x_2 + 4}{4 + 2(x_1 + x_2) + x_1x_2} = 3.$$

Đẳng thức xảy ra khi và chỉ khi $x_1 = x_2 = 2$ hoặc $x_1 = 0$ và $x_2 = 2$, tức là $c = -b = 4a$ hoặc $b = -2a, c = 0$.

*Nhận xét.* Bạn Lê Trọng Cường (8B, THCS Nguyễn Chích, Đông Sơn, Thanh Hóa) còn chỉ ra được $\min P = 2$ đạt được khi $b = c = 0$ bằng cách viết $P = 2 + \dfrac{x_1^2 + x_2^2}{4 + 2(x_1+x_2) + x_1x_2}$ và đề xuất bài toán tổng quát với hai nghiệm thuộc $[0; m]$: tìm $\max \dfrac{2m^2a^2 - 3mab + b^2}{2ma^2 - mab + ac}$. *(Tuyên dương các bạn có lời giải ngắn gọn — Nguyễn Xuân Bình).*

## Bài T5/347

*Xét các tam giác $ABC$ có độ dài các cạnh là $a, b, c$ sao cho thỏa mãn hệ thức $15bc + 10ca + 1964ab = 2006abc$. Tìm giá trị nhỏ nhất của biểu thức*

$$M = \frac{1974}{p-a} + \frac{1979}{p-b} + \frac{25}{p-c}$$

*trong đó $p$ là nửa chu vi của tam giác $ABC$ (15.10.1964 là sinh nhật của THTT).*

**Lời giải.** Nhận xét: Với mọi $x > 0, y > 0$ thì $\dfrac{1}{x} + \dfrac{1}{y} \ge \dfrac{4}{x+y}$ $(1)$, đẳng thức xảy ra khi và chỉ khi $x = y$.

Biến đổi $M$ và sử dụng $(1)$ cùng giả thiết, ta có:

$$\begin{aligned}
M &= 1964\left(\frac{1}{p-a} + \frac{1}{p-b}\right) + 10\left(\frac{1}{p-a} + \frac{1}{p-c}\right) + 15\left(\frac{1}{p-b} + \frac{1}{p-c}\right) \\
&\ge 1964 \cdot \frac{4}{p-a+p-b} + 10 \cdot \frac{4}{p-a+p-c} + 15 \cdot \frac{4}{p-b+p-c} \\
&= 4\left(\frac{1964}{c} + \frac{10}{b} + \frac{15}{a}\right) = 4 \cdot \frac{1964ab + 15bc + 10ac}{abc} = 4 \cdot \frac{2006abc}{abc} = 8024.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $p - a = p - b = p - c$ và $1964ab + 15bc + 10ca = 2006abc \Leftrightarrow a = b = c = \dfrac{1989}{2006} = \dfrac{117}{118}$. Vậy giá trị nhỏ nhất của $M$ là $8024$, đạt được khi $a = b = c = \dfrac{117}{118}$. $\square$

*Nhận xét.* Bài toán tổng quát: Với $x \cdot ab + y \cdot bc + z \cdot ca = t \cdot abc$ ($x, y, z, t > 0$), tìm $\min M = \dfrac{x+z}{p-a} + \dfrac{x+y}{p-b} + \dfrac{y+z}{p-c}$. Ta có $\min M = 4t$, đạt được khi $a = b = c = \dfrac{x+y+z}{t}$. *(Tuyên dương các bạn có lời giải ngắn gọn — Trần Hữu Nam).*

## Bài T6/347

*Cho tứ giác $ABCD$. Lấy các điểm $M, P$ theo thứ tự trên các cạnh $AB, AC$ sao cho $\dfrac{AM}{AB} = \dfrac{CP}{CD}$. Tìm tập hợp trung điểm $I$ của $MP$ khi $M, P$ di động trên $AB, AC$.*

**Lời giải** *(Theo bạn Nguyễn Đức Công, 9D, THCS Lý Nhật Quang, Đô Lương, Nghệ An).*

- **Phần thuận:** Trên tia $CA$ lấy điểm $K$ sao cho $CK = CD$. Từ giả thiết ta có $\dfrac{AM}{AB} = \dfrac{CP}{CK}$ $(1)$. Gọi $H, O$ lần lượt là trung điểm của $BK$ và $AC$, lúc đó $HB = HK$ $(2)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t6-347-hinh-1.svg' | relative_url }}" alt="Bài T6/347 — Hình 1 (trường hợp CA lớn hơn hoặc bằng CD)">
  <figcaption>Bài T6/347 — Hình 1 ($CA \ge CD$)</figcaption>
</figure>

Qua $M, P$ kẻ các đường thẳng song song với $BK$, chúng cắt $AH, CH$ theo thứ tự tại $N$ và $Q$. Theo định lí Thalès: $\dfrac{MN}{HB} = \dfrac{AM}{AB}$; $\dfrac{PQ}{HK} = \dfrac{CP}{CK}$. Kết hợp với $(1), (2)$ ta được $MN = PQ$, dẫn đến $MNPQ$ là hình bình hành. Do đó trung điểm $I$ của $MP$ cũng chính là trung điểm của $NQ$. Lại có:

$$\frac{AN}{AH} = \frac{AM}{AB}; \qquad \frac{CQ}{CH} = \frac{CP}{CK}. \qquad (3)$$

Từ $(1), (3)$ suy ra $NQ \parallel AC$. Theo bổ đề hình thang suy ra $H, I, O$ thẳng hàng, hay $I$ thuộc đoạn $HO$.

*Lưu ý:* Nếu $CA \ge CD$ thì $I$ thuộc đoạn $HO$ *(h. 1)*. Nếu $CA < CD$, gọi $E$ là giao điểm của $HO$ với $AB$, thế thì $I$ thuộc đoạn $EO$ *(h. 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t6-347-hinh-2.svg' | relative_url }}" alt="Bài T6/347 — Hình 2 (trường hợp CA nhỏ hơn CD)">
  <figcaption>Bài T6/347 — Hình 2 ($CA < CD$)</figcaption>
</figure>

- **Phần đảo:** Xét trường hợp $CA \ge CD$ ($CA < CD$ làm tương tự). Lấy $I$ bất kì trên đoạn $HO$. Qua $I$ kẻ đường thẳng song song với $AC$ cắt $AH, CH$ theo thứ tự tại $N, Q$. Qua $N, Q$ kẻ các đường thẳng song song với $BK$, chúng cắt $AB, AC$ lần lượt tại $M$ và $P$. Do $NQ \parallel AC$, mà $O$ là trung điểm của $AC$ nên $I$ là trung điểm của $NQ$. Ta có:

$$\frac{AN}{AH} = \frac{CQ}{CH} = \frac{MN}{HB} = \frac{AM}{AB}; \qquad \frac{CP}{CK} = \frac{PQ}{HK} = \frac{CQ}{CH},$$

suy ra $\dfrac{PQ}{HK} = \dfrac{MN}{HB}$ $(4)$ và $\dfrac{CP}{CK} = \dfrac{AM}{AB}$ $(5)$. Vì $HK = HB$ nên từ $(4)$ ta thấy $MNPQ$ là hình bình hành, dẫn đến $I$ là trung điểm của $MP$. Mặt khác $CK = CD$ nên từ $(5)$ ta có $\dfrac{AM}{AB} = \dfrac{CP}{CD}$ (đpcm).

- **Kết luận:** Nếu $CA \ge CD$ thì tập hợp các điểm $I$ là đoạn $HO$. Nếu $CA < CD$ thì tập hợp các điểm $I$ là đoạn $EO$. $\square$

*(Tuyên dương 5 bạn có lời giải đúng — Hồ Quang Vinh).*

## Bài T7/347

*Tam giác $ABC$ có $\widehat{BAC} = 135^\circ$. $AM$ và $BN$ là các đường cao. Đường thẳng $MN$ cắt đường trung trực của $AC$ tại $P$. Gọi $D$ và $E$ theo thứ tự là trung điểm của $NP$ và $BC$. Chứng minh rằng tam giác $ADE$ là tam giác vuông cân.*

**Lời giải.** Gọi $I$ là trung điểm của $AC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t7-347.svg' | relative_url }}" alt="Hình vẽ giải Bài T7/347">
  <figcaption>Hình vẽ Bài T7/347</figcaption>
</figure>

Ta có $\widehat{MPI} = \widehat{BNM} = \widehat{BAM}$. Suy ra $\widehat{MPI} = 90^\circ - \widehat{ABC} = 45^\circ + \widehat{ACB}$ (vì $\widehat{BAN} = \widehat{ABC} + \widehat{ACB}$). Nên $2\widehat{MPI} = 90^\circ + 2\widehat{ACB}$.

Mặt khác $\widehat{MIP} = 90^\circ - \widehat{MIA} = 90^\circ - 2\widehat{ACB}$. Do đó $2\widehat{MPI} + \widehat{MIP} = 180^\circ$. Từ đó tam giác $MIP$ cân tại $I$ hay $IP = IM$. Suy ra $IP = IA = IC$ hay tam giác $APC$ vuông cân tại $P$. Gọi $F$ là trung điểm của $NC$. Khi đó tứ giác $AMEF$ nội tiếp được $(1)$.

Lại có $\widehat{DME} = 135^\circ$ (vì $\widehat{CBA} = \widehat{CNM}$) và $\widehat{DFE} = \widehat{IPC} = 45^\circ$ (do $DF \parallel PC$) nên tứ giác $DMEF$ nội tiếp được $(2)$.

Từ $(1)$ và $(2)$ suy ra tứ giác $ADME$ nội tiếp được. Do đó $\widehat{ADE} = 90^\circ$ và $\widehat{DEA} = \widehat{DMA} = 45^\circ$. Vậy tam giác $ADE$ vuông cân tại $D$. $\square$

*(Tuyên dương các bạn có lời giải tốt — Bính Nam Hà).*

## Bài T8/347

*Cho $167$ tập hợp $A_1, A_2, \dots, A_{167}$ thỏa mãn các điều kiện sau:*

*(1) $\displaystyle\sum_{i=1}^{167} |A_i| = 2004$;*

*(2) $|A_j| = |A_i| \cdot |A_i \cap A_j|$ với mọi $i, j \in \{1, 2, \dots, 167\}$ và $i \ne j$.*

*Tính $\left|\displaystyle\bigcup_{i=1}^{167} A_i\right|$, trong đó $|A|$ là kí hiệu số phần tử của tập hợp $A$.*

**Lời giải** *(Theo bạn Nguyễn Minh Hằng, $10A_0$, THPT Yên Phong I, Bắc Ninh).*

- Ta có $|A_j| = |A_i| \cdot |A_j \cap A_i|$ và $|A_i| = |A_j| \cdot |A_i \cap A_j|$. Suy ra $|A_i| = |A_i| \cdot |A_i \cap A_j|^2$. Nếu $|A_i| = 0$ thì từ $(2)$ suy ra $|A_j| = 0, \forall j \ne i$, mâu thuẫn với $(1)$. Vậy $|A_i| \ne 0$. Do đó $|A_i \cap A_j| = 1$ ($i \ne j$) và $|A_i| = |A_j|$. Suy ra $|A_i| = \dfrac{2004}{167} = 12, \forall i$.
- Xét tập $A_1$. Mỗi tập $A_2, \dots, A_{167}$ đều chứa đúng $1$ phần tử của $A_1$. Theo nguyên lí Dirichlet, có ít nhất $\left\lceil\dfrac{166}{12}\right\rceil = 14$ tập cùng chứa một phần tử của $A_1$. Không giảm tổng quát giả sử $14$ tập $A_2, \dots, A_{15}$ cùng chứa phần tử $a \in A_1$. Ta sẽ chứng minh $a \in A_i, \forall i$.

  Thật vậy, giả sử tồn tại $i > 15$ mà $a \notin A_i$. Đặt $B_i = A_i \setminus \{a\}$. Khi đó với mỗi $A_j$ ($j = 2, \dots, 15$) ta có $|A_j \cap A_i| = 1$, giả sử $A_j \cap A_i = \{b_j\}$. Ta có $b_{j_1} \ne b_{j_2}$ (vì nếu $b_{j_1} = b_{j_2}$ thì hai tập $A_{j_1}$ và $A_{j_2}$ có hai phần tử chung là $a$ và $b_{j_1}$, trái với $|A_{j_1} \cap A_{j_2}| = 1$). Như vậy $b_2, \dots, b_{15}$ là $14$ phần tử phân biệt thuộc $A_i$, mâu thuẫn vì $|A_i| = 12$. Vậy với mọi $i \ne j$ ta có $A_i \cap A_j = \{a\}$.
- Đặt $B_i = A_i \setminus \{a\}$ với mọi $i$ thì $B_i \cap B_j = \varnothing$ với mọi $i \ne j$. Do vậy:

$$\left|\bigcup_{i=1}^{167} A_i\right| = \left|\left(\bigcup_{i=1}^{167} B_i\right) \cup \{a\}\right| = \sum_{i=1}^{167} |B_i| + |\{a\}| = 167 \cdot 11 + 1 = 1838. \quad \square$$

*(Tuyên dương các bạn có lời giải tốt — Đặng Hùng Thắng).*

## Bài T9/347

*Tìm tất cả những hàm số $f$ liên tục trên $\mathbb{R}$, thỏa mãn điều kiện $f_3(x) + f(x) = 2x$ với mọi $x \in \mathbb{R}$, trong đó $f_3(x) = f(f(f(x)))$.*

**Lời giải** *(Theo đa số các bạn).*

Trước hết ta chứng minh $f$ là một đơn ánh. Thật vậy, nếu $f(x_1) = f(x_2)$ thì hiển nhiên $f_3(x_1) = f_3(x_2)$. Do đó $f_3(x_1) + f(x_1) = f_3(x_2) + f(x_2)$, nên suy ra $2x_1 = 2x_2$ hay $x_1 = x_2$.

Tiếp theo, ta chứng minh mọi nghiệm của bài toán (nếu tồn tại) là một hàm số đơn điệu thực sự (hoặc đồng biến hoặc nghịch biến trên $\mathbb{R}$).

- **Cách 1** *(Theo bạn Phan Tiến Dũng, 11T, THPT chuyên Hưng Yên).* Với cặp số $\alpha, \beta \in \mathbb{R}$ ($\alpha < \beta$) tùy ý và mọi cặp $x, y \in (\alpha; \beta)$ ($x < y$), xét hàm $g(t) = f((1-t)\beta + ty) - f((1-t)\alpha + tx)$, $t \in [0; 1]$. Vì $g(t)$ liên tục trên $[0; 1]$ và $f$ đơn ánh nên $g(0) = f(\beta) - f(\alpha) \ne 0$, $g(1) = f(y) - f(x) \ne 0$. Nếu $g(0)g(1) < 0$ thì tồn tại $\gamma \in (0; 1)$ để $g(\gamma) = 0$, kéo theo $(1-\gamma)\beta + \gamma y = (1-\gamma)\alpha + \gamma x$, vô lí vì $(1-\gamma)\beta + \gamma y > (1-\gamma)\alpha + \gamma x$. Suy ra $g(0)g(1) > 0$, tức $(f(\beta)-f(\alpha))(f(y)-f(x)) > 0$. Vậy $f$ luôn đồng biến hoặc luôn nghịch biến.
- **Cách 2** *(Theo đa số các bạn).* Giả sử $f$ không đơn điệu, tồn tại $x_1 < x_2 < x_3$ sao cho $f(x_1) < f(x_2), f(x_2) > f(x_3)$ (hoặc ngược lại). Lấy $a \in (f(x_1); f(x_2)) \cap (f(x_3); f(x_2))$. Do $f$ liên tục nên tồn tại $y_1 \in (x_1; x_2)$ và $y_2 \in (x_2; x_3)$ sao cho $f(y_1) = f(y_2) = a$, mâu thuẫn tính đơn ánh.

Giả sử $f(x)$ đồng biến (trường hợp nghịch biến xét tương tự; thực tế nếu $f$ nghịch biến thì $f_3$ nghịch biến nên $f_3(x) + f(x)$ nghịch biến, mâu thuẫn với $2x$ đồng biến). Nếu $f(x_0) > x_0$ thì $f_3(x_0) > x_0$ nên $f_3(x_0) + f(x_0) > 2x_0$, vô lí. Tương tự không thể có $f(x_0) < x_0$. Vậy $f(x) \equiv x$. Thử lại thỏa mãn đề bài. $\square$ *(Nguyễn Văn Mậu).*

## Bài T10/347

*Tìm giá trị nhỏ nhất của biểu thức*

$$H = \frac{x^2}{y+z} + \frac{y^2}{z+x} + \frac{z^2}{x+y},$$

*trong đó $x, y, z$ là các số dương thỏa mãn $\sqrt{x^2+y^2} + \sqrt{y^2+z^2} + \sqrt{z^2+x^2} = 2006$.*

**Lời giải.** Đặt $a = \sqrt{y^2+z^2}$, $b = \sqrt{z^2+x^2}$, $c = \sqrt{x^2+y^2}$ thì $a, b, c > 0$ và $a + b + c = 2006$. Ta có $a^2 = y^2+z^2$, $b^2 = z^2+x^2$, $c^2 = x^2+y^2$. Cộng theo vế ta được:

$$\frac{a^2+b^2+c^2}{2} = x^2 + y^2 + z^2 \qquad (1)$$

Do đó $x^2 = \dfrac{b^2+c^2-a^2}{2}$, $y^2 = \dfrac{c^2+a^2-b^2}{2}$, $z^2 = \dfrac{a^2+b^2-c^2}{2}$. Lại chú ý $2(x^2+y^2) \ge (x+y)^2 \Rightarrow \sqrt{2}\,c \ge x+y$. Tương tự $\sqrt{2}\,a \ge y+z$, $\sqrt{2}\,b \ge z+x$ $(2)$.

Từ $(1)$ và $(2)$ suy ra:

$$\begin{aligned}
H &\ge \frac{1}{2\sqrt{2}}\left(\frac{b^2+c^2-a^2}{a} + \frac{c^2+a^2-b^2}{b} + \frac{a^2+b^2-c^2}{c}\right) \\
&= \frac{1}{2\sqrt{2}}\left((a^2+b^2+c^2)\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 2(a+b+c)\right) \\
&\ge \frac{1}{2\sqrt{2}}\left(\frac{1}{3}(a+b+c)^2\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) - 2(a+b+c)\right) \\
&\ge \frac{1}{2\sqrt{2}}\left(\frac{1}{3}(a+b+c)^2 \cdot \frac{9}{a+b+c} - 2(a+b+c)\right) = \frac{a+b+c}{2\sqrt{2}} = \frac{2006}{2\sqrt{2}} = \frac{1003\sqrt{2}}{2}.
\end{aligned}$$

Đẳng thức xảy ra khi và chỉ khi $x = y = z = \dfrac{1003\sqrt{2}}{3}$. Vậy $\min H = \dfrac{1003\sqrt{2}}{2}$. $\square$

*(Tuyên dương nhiều bạn THCS có lời giải tốt — Nguyễn Minh Đức).*

## Bài T11/347

*Tam giác nhọn $ABC$ có các đường cao $AD, BE, CF$ và $O$ là tâm đường tròn ngoại tiếp tam giác. Gọi $M, N, P$ theo thứ tự là trung điểm của $BC, CA, AB$. Gọi điểm đối xứng của $D$ qua $M$ là $D_1$, của $E$ qua $N$ là $E_1$, của $F$ qua $P$ là $F_1$. Chứng minh rằng điểm $O$ nằm trong tam giác $D_1E_1F_1$.*

**Lời giải.** Do tam giác $ABC$ nhọn nên điểm $O$ nằm trong tam giác $ABC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-t11-347.svg' | relative_url }}" alt="Hình vẽ giải Bài T11/347">
  <figcaption>Hình vẽ Bài T11/347</figcaption>
</figure>

Gọi $I$ là giao điểm của đoạn $D_1E_1$ và tia $CO$. Vì tam giác $ABC$ nhọn nên $CD_1 = BD = AB\cos B$, $CE_1 = AE = AB\cos A$.

$$\Rightarrow \frac{CD_1}{CE_1} = \frac{\cos B}{\cos A} = \frac{OC\cos B}{OC\cos A} = \frac{ON}{OM} \Rightarrow CD_1 \cdot OM = CE_1 \cdot ON \Rightarrow S_{COD_1} = S_{COE_1} \Rightarrow I \text{ là trung điểm của } D_1E_1.$$

Suy ra:

$$\begin{aligned}
4CI^2 &= (\overrightarrow{CD_1} + \overrightarrow{CE_1})^2 = (\overrightarrow{DB} + \overrightarrow{EA})^2 \\
&= AB^2\cos^2 B + AB^2\cos^2 A + 2AB^2\cos B\cos A\cos C \\
&= AB^2(1 - \cos^2 C) = AB^2\sin^2 C
\end{aligned}$$

(vì $\cos^2 A + \cos^2 B + \cos^2 C = 1 - 2\cos A\cos B\cos C$). Từ đó $2CI = AB\sin C = 2CO\sin^2 C < 2CO \Rightarrow CI < CO$. Suy ra $O$ nằm ngoài tam giác $CD_1E_1$.

Chứng minh tương tự $O$ nằm ngoài hai tam giác $BD_1F_1$, $AE_1F_1$. Mà $O$ nằm trong tam giác $ABC$ nên $O$ nằm trong tam giác $D_1E_1F_1$. $\square$

*Nhận xét.* Một số bạn chứng minh hệ thức $\sin 2A\,\overrightarrow{OD_1} + \sin 2B\,\overrightarrow{OE_1} + \sin 2C\,\overrightarrow{OF_1} = \vec{0}$ cũng suy ra được $O$ nằm trong $\triangle D_1E_1F_1$. *(Tuyên dương các bạn có lời giải đúng và gọn — Hoàng Trọng Hảo).*

## Bài T12/347

*Gọi $G_1, G_2, G_3, G_4$ theo thứ tự là trọng tâm các mặt $BCD, CDA, DAB, ABC$ của tứ diện $ABCD$. Gọi $A_1, B_1, C_1, D_1$ theo thứ tự là giao điểm của $AG_1, BG_2, CG_3, DG_4$ với mặt cầu ngoại tiếp tứ diện. Chứng minh rằng*

$$\frac{AG_1}{AA_1} + \frac{BG_2}{BB_1} + \frac{CG_3}{CC_1} + \frac{DG_4}{DD_1} \le \frac{8}{3}.$$

**Lời giải.** Rất nhiều bạn đã phát hiện ra rằng bài toán này chính là bài T12/337 và đã có lời giải trên THTT số 341 (tháng 11/2005). Chính vì vậy, THTT xin giới thiệu với bạn đọc bài toán mới (mở rộng của T12/347 và T12/337):

**Bài toán mới.** *Cho tứ diện $A_1A_2A_3A_4$ và điểm $M$ nằm trong tứ diện. Các đường thẳng $A_1M, A_2M, A_3M, A_4M$ theo thứ tự cắt các mặt đối diện với các đỉnh $A_1, A_2, A_3, A_4$ tại $M_1, M_2, M_3, M_4$ và cắt mặt cầu tâm $O$, bán kính $R$ ngoại tiếp tứ diện một lần nữa tại $A'_1, A'_2, A'_3, A'_4$. Giả sử $\displaystyle\sum_{i=1}^4 \alpha_i \overrightarrow{MA_i} = \vec{0}$ với $\displaystyle\sum_{i=1}^4 \alpha_i = 1$. Chứng minh rằng*

$$\sum_{i=1}^4 \alpha_i(1 - \alpha_i)\frac{A_iM_i}{A_iA'_i} \le \frac{1}{2}. \qquad (*)$$

**Lời giải bài toán mới.** Những nhận xét sau đây được chứng minh dễ dàng:

$$0 < \alpha_i < 1 \quad (1); \qquad (1-\alpha_i)A_iM_i = A_iM \quad (2); \qquad R^2 - OM^2 = \sum_{i=1}^4 \alpha_i A_iM^2 \quad (3);$$

$$A_iM \cdot A'_iM = R^2 - OM^2 \quad (4); \qquad \frac{1}{4}\left(\frac{1}{x} + \frac{1}{y}\right) \ge \frac{1}{x+y} \ \ \forall x, y > 0 \quad (5).$$

Trở lại việc giải bài toán mới. Ta có:

$$\begin{aligned}
\sum_{i=1}^4 \alpha_i(1-\alpha_i)\frac{A_iM_i}{A_iA'_i} &= \sum_{i=1}^4 \frac{\alpha_i A_iM}{A_iA'_i} = \sum_{i=1}^4 \frac{\alpha_i A_iM^2}{A_iM(A_iM + A'_iM)} \\
&= \sum_{i=1}^4 \frac{\alpha_i A_iM^2}{A_iM^2 + R^2 - OM^2} \\
&\le \frac{1}{4}\sum_{i=1}^4 \alpha_i A_iM^2\left(\frac{1}{A_iM^2} + \frac{1}{R^2 - OM^2}\right) \\
&= \frac{1}{4}\sum_{i=1}^4 \alpha_i + \frac{1}{4} \cdot \frac{\sum_{i=1}^4 \alpha_i A_iM^2}{R^2 - OM^2} = \frac{1}{4} + \frac{1}{4} = \frac{1}{2}.
\end{aligned}$$

Đẳng thức xảy ra $\Leftrightarrow A_iM^2 = R^2 - OM^2 \ (i=1,2,3,4) \Leftrightarrow M \equiv O$. Khi $\alpha_i = \dfrac{1}{4}$ ta nhận được bài toán T12/347 và T12/337. $\square$ *(Nguyễn Minh Hà).*

## Bài L1/347

*Một máng hình nón với góc ở đỉnh là $2\alpha$ chứa hai vật nhỏ tích điện như nhau cùng khối lượng $m$ và nối với nhau bằng một sợi dây ở cùng độ cao $h$ (hình vẽ). Ban đầu hai vật nằm trong mặt phẳng thẳng đứng chứa đỉnh hình nón. Sau khi đốt dây, hai vật bắt đầu chuyển động lên trên dọc theo bề mặt của máng trong mặt phẳng thẳng đứng và khi tới độ cao $H$ phía trên đỉnh hình nón thì hai vật bay ra ngoài với vận tốc $v$. Hệ số ma sát của vật với bề mặt máng là $\mu = a\tan\alpha$ ($a < 1$). Tính điện tích $q$ của mỗi vật.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-l1-347.svg' | relative_url }}" alt="Hình vẽ Bài L1/347 — Hai vật tích điện trong máng hình nón">
  <figcaption>Hình vẽ Bài L1/347</figcaption>
</figure>

**Hướng dẫn giải.** Điện tích $q$ có thể âm hoặc dương. Năng lượng của hệ tại thời điểm ban đầu là

$$E_1 = k \cdot \frac{q^2}{2h\tan\alpha} \qquad (\text{với } k = 9 \cdot 10^9\text{ đvSI}).$$

Năng lượng của hệ tại thời điểm hai vật bắt đầu rời khỏi máng là

$$E_2 = 2\frac{mv^2}{2} + k \cdot \frac{q^2}{2H\tan\alpha} + 2mg(H - h).$$

Gọi $F_{\text{ms}}$ và $F_{\text{đ}}$ tương ứng là lực ma sát và lực tĩnh điện tác dụng lên mỗi vật, ta có:

$$F_{\text{ms}} = \mu N = \mu(F_{\text{đ}}\cos\alpha + mg\sin\alpha).$$

Công nguyên tố của lực ma sát thực hiện lên mỗi vật trong dịch chuyển $\Delta s$ dọc theo máng là:

$$\Delta A = -F_{\text{ms}}\Delta s = -\bigl[\mu\cot\alpha(F_{\text{đ}}\Delta x) + \mu\tan\alpha(mg\Delta h)\bigr],$$

với $\Delta x$ và $\Delta h$ tương ứng là độ dời theo phương ngang và phương thẳng đứng. Tổng công ma sát đã thực hiện là:

$$A_{\text{ms}} = 2\sum \Delta A = -\Bigl[2\mu\cot\alpha\Bigl(\sum F_{\text{đ}}\Delta x\Bigr) + 2\mu\tan\alpha\Bigl(\sum mg\Delta h\Bigr)\Bigr].$$

Mặt khác $2\sum mg\Delta h = 2mg(H - h)$ và $2\sum F_{\text{đ}}\Delta x = -\Delta w_t$ (độ biến thiên thế năng tĩnh điện). Áp dụng định luật bảo toàn năng lượng $E_2 - E_1 = A_{\text{ms}}$, tìm được:

$$q = \pm\sqrt{\frac{2mHh\tan\alpha\bigl[v^2 + 2g(H-h)(1 + a\tan^2\alpha)\bigr]}{k(H-h)(1-a)}}. \quad \square$$

*(Tuyên dương 4 bạn có lời giải đúng từ Hưng Yên, Nghệ An, Khánh Hòa, TP. Hồ Chí Minh — Mai Anh).*

## Bài L2/347

*Một mạch điện như sơ đồ dưới, trong đó $u_{AB} = 200\sqrt{2}\sin 100\pi t\text{ (V)}$; $R = 75\ (\Omega)$; $C = \dfrac{10^{-4}}{\pi}\text{ (F)}$; $L = \dfrac{2}{\pi}\text{ (H)}$. Viết biểu thức cường độ dòng điện tức thời qua mạch chính trong mỗi trường hợp sau: 1) $K_1$ mở, $K_2$ đóng; 2) $K_1$ đóng, $K_2$ mở; 3) $K_1$ và $K_2$ cùng mở; 4) $K_1$ và $K_2$ cùng đóng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-l2-347-mach.svg' | relative_url }}" alt="Sơ đồ mạch điện Bài L2/347">
  <figcaption>Sơ đồ mạch điện Bài L2/347</figcaption>
</figure>

**Lời giải.** Gọi $\varphi$ là độ lệch pha giữa dòng điện và hiệu điện thế. Ta có $Z_L = L\omega = 200\ (\Omega)$, $Z_C = \dfrac{1}{C\omega} = 100\ (\Omega)$.

1) **$K_1$ mở, $K_2$ đóng:** Mạch chỉ có cuộn cảm $L$. $I_L = \dfrac{U_{AB}}{Z_L} = \dfrac{200}{200} = 1\text{ (A)}$. Dòng điện $i_L$ trễ pha so với $u_{AB}$ góc $\dfrac{\pi}{2}$. Vậy $i_L = \sqrt{2}\sin\left(100\pi t - \dfrac{\pi}{2}\right)\text{ (A)}$.

2) **$K_1$ đóng, $K_2$ mở:** Mạch chỉ có tụ điện $C$. $I_C = \dfrac{U_{AB}}{Z_C} = \dfrac{200}{100} = 2\text{ (A)}$. Dòng điện $i_C$ sớm pha so với $u_{AB}$ góc $\dfrac{\pi}{2}$. Vậy $i_C = 2\sqrt{2}\sin\left(100\pi t + \dfrac{\pi}{2}\right)\text{ (A)}$.

3) **$K_1$ và $K_2$ cùng mở:** Mạch gồm $L, R, C$ mắc nối tiếp. Tổng trở $Z_{AB} = \sqrt{R^2 + (Z_L - Z_C)^2} = \sqrt{75^2 + (200-100)^2} = 125\ (\Omega)$. $I = \dfrac{U_{AB}}{Z_{AB}} = \dfrac{200}{125} = 1{,}6\text{ (A)}$; $\tan\varphi = \dfrac{Z_L - Z_C}{R} = \dfrac{4}{3} \Rightarrow \varphi \approx 0{,}9273\text{ (rad)}$. Vậy $i \approx 1{,}6\sqrt{2}\sin(100\pi t - 0{,}9273)\text{ (A)}$.

4) **$K_1$ và $K_2$ cùng đóng:** Mạch gồm $L, R, C$ mắc song song. $I_L = 1\text{ (A)}$, $I_C = 2\text{ (A)}$, $I_R = \dfrac{200}{75} = \dfrac{8}{3}\text{ (A)}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/351/figures/giai-l2-347-vecto.svg' | relative_url }}" alt="Giản đồ vectơ Bài L2/347">
  <figcaption>Giản đồ vectơ Bài L2/347</figcaption>
</figure>

Theo giản đồ vectơ: $I = \sqrt{I_R^2 + (I_C - I_L)^2} \approx 2{,}848\text{ (A)}$; $\tan\varphi = \dfrac{I_C - I_L}{I_R} = 0{,}375 \Rightarrow \varphi \approx 0{,}359\text{ (rad)}$. Vậy $i \approx 2{,}848\sqrt{2}\sin(100\pi t + 0{,}359)\text{ (A)}$. $\square$

*(Tuyên dương nhiều bạn có lời giải tốt trên cả nước — Nguyễn Văn Thuận).*
