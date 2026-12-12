---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 334)"
slug: "13-giai-bai-ky-truoc-334"
section: "Giải bài kì trước"
author: "THTT"
issue: 338
month: "08"
year: 2005
magazine_pages: "19–28"
pages: "19–28"
lang: vi
permalink: /thtt/338/13-giai-bai-ky-truoc-334/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

## Bài T1/334 (Lớp 6)

**Đề bài.** Tính tổng $S$ gồm $23$ số hạng:

$$S = \frac{1}{1\cdot 2\cdot 3} + \frac{1}{2\cdot 3\cdot 4} + \cdots + \frac{1}{(n-1)n(n+1)} + \cdots + \frac{1}{23\cdot 24\cdot 25}.$$

**Lời giải.** Dễ thấy rằng với mỗi số tự nhiên $n > 1$, ta có:

$$\frac{2}{(n-1)\cdot n\cdot (n+1)} = \frac{(n+1) - (n-1)}{(n-1)\cdot n\cdot (n+1)} = \frac{1}{(n-1)\cdot n} - \frac{1}{n\cdot (n+1)}.$$

Sử dụng hệ thức trên cho từng số hạng trong tổng sau:

$$2S = \frac{2}{1\cdot 2\cdot 3} + \frac{2}{2\cdot 3\cdot 4} + \cdots + \frac{2}{(n-1)\cdot n\cdot (n+1)} + \cdots + \frac{2}{23\cdot 24\cdot 25}$$

$$= \frac{1}{1\cdot 2} - \frac{1}{2\cdot 3} + \frac{1}{2\cdot 3} - \frac{1}{3\cdot 4} + \cdots + \frac{1}{(n-1)\cdot n} - \frac{1}{n(n+1)} + \cdots + \frac{1}{23\cdot 24} - \frac{1}{24\cdot 25}.$$

Để ý rằng trong vế phải của hệ thức trên, trừ số hạng đầu và cuối, các số hạng còn lại tạo thành từng cặp đối nhau. Do đó có thể rút gọn:

$$2S = \frac{1}{1\cdot 2} - \frac{1}{24\cdot 25} = \frac{299}{600}.$$

Vậy $S = \dfrac{299}{1200}$.

**Nhận xét.**
1. Một số bạn sử dụng phương pháp đồng nhất hệ số: tìm $a, b, c$ thỏa mãn $\dfrac{1}{(n-1)\cdot n\cdot (n+1)} = \dfrac{a}{n-1} + \dfrac{b}{n} + \dfrac{c}{n+1}$, thu được $\dfrac{1}{(n-1)\cdot n\cdot (n+1)} = \dfrac{1}{2(n-1)} - \dfrac{1}{n} + \dfrac{1}{2(n+1)}$, rồi rút gọn tổng $S$.
2. Một số bạn đã tính các bài toán tổng quát:

   $$S_1 = \frac{1}{1\cdot 2\cdot 3} + \frac{1}{2\cdot 3\cdot 4} + \cdots + \frac{1}{n\cdot(n+1)\cdot(n+2)},$$

   $$S_2 = \frac{1}{1\cdot 2\cdot 3\cdot 4} + \frac{1}{2\cdot 3\cdot 4\cdot 5} + \cdots + \frac{1}{n\cdot(n+1)\cdot(n+2)\cdot(n+3)}.$$

3. Bạn Nguyễn Văn Thuyên (6H1, THCS thị trấn Chờ, Yên Phong, Bắc Ninh) từ kết quả $\dfrac{1}{1\cdot 2\cdot 3} + \dfrac{1}{2\cdot 3\cdot 4} + \cdots + \dfrac{1}{(n-1)n(n+1)} = \dfrac{1}{4} - \dfrac{1}{2n(n+1)} < \dfrac{1}{4}$ và $\dfrac{1}{k^3} < \dfrac{1}{k^3 - k} = \dfrac{1}{(k-1)k(k+1)}$ đã đề xuất bài toán: *Chứng minh rằng với mọi số tự nhiên $n \ge 2$, ta có $\dfrac{1}{2^3} + \dfrac{1}{3^3} + \dfrac{1}{4^3} + \cdots + \dfrac{1}{n^3} < \dfrac{1}{4}$.*
4. Có tới gần $700$ bạn tham gia giải bài toán trên và hầu hết có lời giải đúng *(Tòa soạn tuyên dương các bạn tiêu biểu đến từ Nghệ An, Đắk Lắk, Hà Nội, TP Hồ Chí Minh, Bình Thuận, Quảng Nam, Khánh Hòa, Bình Định, Sóc Trăng, Quảng Trị, Quảng Bình, Yên Bái)*.

*NGUYỄN ANH DŨNG*

---

## Bài T2/334 (Lớp 7)

**Đề bài.** Cho tam giác $ABC$ với góc $A$ không vuông và góc $B$ khác $135^\circ$. Gọi $M$ là trung điểm của $BC$. Về phía ngoài $\triangle ABC$ vẽ tam giác $ABD$ vuông cân đáy $AB$. Đường thẳng qua $A$ vuông góc với $AB$ và đường thẳng qua $C$ song song với $MD$ cắt nhau tại $E$. Đường thẳng $AB$ cắt $CE$ tại $P$ và cắt $DM$ tại $Q$. Chứng minh rằng $Q$ là trung điểm của $BP$.

**Lời giải.** Trên tia đối của tia $MQ$ lấy điểm $H$ sao cho $MH = MQ$. Xét $\triangle BMQ$ và $\triangle CMH$ có $MB = MC$ (gt), $MQ = MH$, $\widehat{BMQ} = \widehat{CMH}$ (đối đỉnh), do đó $\triangle BMQ = \triangle CMH$ (c.g.c). Suy ra $BQ = CH$ (1) và $\widehat{MBQ} = \widehat{MCH}$. Hai góc $MBQ$ và $MCH$ ở vị trí so le trong, chúng bằng nhau, do đó $BQ \parallel CH$ hay $PQ \parallel CH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-t2-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/334">
  <figcaption>Hình vẽ Bài T2/334</figcaption>
</figure>

Nối $PH$. Xét $\triangle PQH$ và $\triangle HCP$ có $PH$ chung, $\widehat{CPH} = \widehat{QHP}$ (so le trong, $PC \parallel QH$), $\widehat{QPH} = \widehat{CHP}$ (so le trong, $PQ \parallel CH$), từ đó $\triangle PQH = \triangle HCP$ (g.c.g). Suy ra $PQ = CH$ (2).

Dễ thấy $Q$ nằm giữa $B$ và $P$ dù góc $B$ nhỏ hơn hay lớn hơn $135^\circ$. Từ (1) và (2) suy ra $Q$ là trung điểm của $BP$.

**Nhận xét.** Nhiều bạn tham gia giải đúng; một số bạn dùng bổ đề đường trung bình của tam giác nên không cần giả thiết $AB \perp AE$ và $\triangle ABD$ vuông cân, tuy nhiên các giả thiết này là cần để cho $Q$ nằm giữa $B$ và $P$. *(Tòa soạn biểu dương các bạn có lời giải chính xác, ngắn gọn từ Vĩnh Phúc, Hưng Yên, Thanh Hóa, Hà Tĩnh, Quảng Ngãi, Khánh Hòa).*

*NGUYỄN XUÂN BÌNH*

---

## Bài T3/334

**Đề bài.** Tìm số tự nhiên lẻ $n$ nhỏ nhất sao cho $n^2$ biểu diễn được thành tổng của một số lẻ các số chính phương liên tiếp.

**Lời giải.** Giả sử số lẻ $n^2$ biểu diễn được thành $2k + 1$ số chính phương liên tiếp với $k > 0$, nghĩa là

$$n^2 = (a - k)^2 + (a - k + 1)^2 + \cdots + a^2 + \cdots + (a + k)^2$$

hay $n^2 = (2k + 1)a^2 + 2(1 + 2^2 + 3^2 + \cdots + k^2)$, tức là

$$3n^2 = 3(2k + 1)a^2 + k(k + 1)(2k + 1). \tag{1}$$

Chú ý rằng với $n$ lẻ thì $n^2 = (2t + 1)^2 = 4t(t + 1) + 1 = 8s + 1$ với $t, s$ nguyên. Vì $a^2$ cũng lẻ nên $a^2 = 8r + 1$ với $r$ nguyên. Từ đó và từ (1) có

$$3(8s + 1) = 3(2k + 1)(8r + 1) + k(k + 1)(2k + 1),$$

suy ra $6k + k(k + 1)(2k + 1) = k(6 + (k + 1)(2k + 1))$ chia hết cho $8$ (2).

a) Nếu $k$ chẵn thì $6 + (k + 1)(2k + 1)$ lẻ nên $k$ phải chia hết cho $8$.

b) Nếu $k$ lẻ, đặt $k = 8p + r$ với $r = 1, 3, 5, 7$, thay vào (2) được $6 + (8k + r)(16k + 2r + 1) = 8v + 6 + (r + 1)(2r + 1)$ chia hết cho $8$ (với $v$ nguyên). Thử với $r = 1, 3, 5, 7$ chỉ có $r = 5$ thỏa mãn. Vậy $k = 8p + 5$.

- **Xét $k = 5$.** Từ (1) có $n^2 = 11a^2 + 110$ hay $n^2 = 11(a^2 + 10)$ (3). Suy ra $a^2 + 10 = a^2 - 1 + 11 = (a - 1)(a + 1) + 11$ chia hết cho $11$. Chú ý rằng số lẻ $a > k = 5$ nên thử với $a = 21, 23, \ldots$ thấy $a = 23$, $n = 77$ thỏa mãn (3). Còn với $k = 8p + 5 \ge 13$ thì

  $$n^2 \ge (2k + 1)k^2 + \frac{k(k + 1)(2k + 1)}{3} > 77^2.$$

- **Xét $k = 8$.** Từ (1) có $n^2 = 17a^2 + 17 \cdot 24$ (4). Phương trình (4) không có nghiệm nguyên. Thật vậy, nếu $n$ chia hết cho $3$ thì $a$ phải chia hết cho $3$, khi đó $n^2$ chia hết cho $9$ nhưng vế phải của (4) không chia hết cho $9$; nếu $n = 3m + r$ với $r = 1, 2$ thì $n^2$ chia cho $3$ dư $1$ nhưng vế phải của (4) chia cho $3$ dư $2$. Còn với $k = 8p \ge 16$ thì $n^2 > 77^2$.

Vậy số tự nhiên $n$ nhỏ nhất thỏa mãn đề bài là $n = 77$, lúc đó có

$$77^2 = 18^2 + 19^2 + \cdots + 27^2 + 28^2,$$

tổng này có $11$ số chính phương liên tiếp.

**Nhận xét.** Phương trình (4) tương đương $n^2 = 17(a^2 + 24)$, suy ra $a^2 + 24 \vdots 17$ (5); cũng có thể thử trực tiếp với $a$ lẻ, $8 < a < 19$ để thấy (5) không xảy ra. *(Các bạn có lời giải đúng đến từ Phú Thọ, Bắc Ninh, Nam Định, Quảng Trị, Quảng Nam).*

*VIỆT HẢI*

---

## Bài T4/334

**Đề bài.** Tìm các số dương $a_1, a_2, a_3, a_4$ thỏa mãn các điều kiện:

$$\frac{a_1^2}{a_2 + a_3} + \frac{a_2^2}{a_3 + a_4} + \frac{a_3^2}{a_4 + a_1} + \frac{a_4^2}{a_1 + a_2} = 1 \quad \text{và} \quad a_1^2 + a_2^2 + a_3^2 + a_4^2 \ge 1.$$

**Lời giải.** Đặt:

$$A = \frac{a_1^2}{a_2 + a_3} + \frac{a_2^2}{a_3 + a_4} + \frac{a_3^2}{a_4 + a_1} + \frac{a_4^2}{a_1 + a_2},$$

$$B = a_1^2(a_2 + a_3) + a_2^2(a_3 + a_4) + a_3^2(a_4 + a_1) + a_4^2(a_1 + a_2),$$

$$C = a_1^2(a_2 + a_3)^2 + a_2^2(a_3 + a_4)^2 + a_3^2(a_4 + a_1)^2 + a_4^2(a_1 + a_2)^2,$$

$$D = 2\left[a_1^2(a_2^2 + a_3^2) + a_2^2(a_3^2 + a_4^2) + a_3^2(a_4^2 + a_1^2) + a_4^2(a_1^2 + a_2^2)\right],$$

$$E = a_1^2 + a_2^2 + a_3^2 + a_4^2.$$

Với mọi $x, y$ ta luôn có $2(x^2 + y^2) \ge (x + y)^2$, do đó $D \ge C$ (1).

Dễ dàng biến đổi $E^2 - D = (a_1^2 - a_3^2)^2 + (a_2^2 - a_4^2)^2 \ge 0$, nên $E^2 \ge D$ (2).

Theo BĐT Bu-nhi-a-cốp-xki, ta có: $AB \ge E^2$ (3) và $CE \ge B^2$ (4).

Từ (1), (2), (4) ta có:

$$B^2 \le CE \le DE \le E^3 \Rightarrow B \le E\sqrt{E}.$$

Từ đó và (3) suy ra:

$$A \ge \frac{E^2}{B} \ge \frac{E^2}{E\sqrt{E}} = \sqrt{E} \ge 1.$$

Vậy $A = 1 \Leftrightarrow$ Đẳng thức ở (1), (2), (3), (4) xảy ra $\Leftrightarrow a_1 = a_2 = a_3 = a_4 = \dfrac{1}{2}$.

**Nhận xét.** Đa số các bạn giải theo cách trên *(tương tự bài T3/297, THTT 7/2002; nhiều bạn có lời giải tốt từ Vĩnh Phúc, Bắc Ninh, Hải Dương, Hà Nam, Nam Định, Thanh Hóa, Hà Tĩnh, Đà Nẵng, Khánh Hòa, Kiên Giang)*.

*TRẦN HỮU NAM*

---

## Bài T5/334

**Đề bài.** Tìm giá trị nhỏ nhất của biểu thức

$$T = \frac{a^2}{a^2 + (b + c)^2} + \frac{b^2}{b^2 + (c + a)^2} + \frac{c^2}{c^2 + (a + b)^2}$$

trong đó $a, b, c$ là các số thực khác $0$.

**Lời giải.** Áp dụng các BĐT $(b + c)^2 \le 2(b^2 + c^2)$; $(a + b)^2 \le 2(a^2 + b^2)$; $(c + a)^2 \le 2(c^2 + a^2)$, ta có:

$$T \ge \frac{a^2}{a^2 + 2(b^2 + c^2)} + \frac{b^2}{b^2 + 2(a^2 + c^2)} + \frac{c^2}{c^2 + 2(a^2 + b^2)}$$

hay

$$T + 3 \ge \left(\frac{a^2}{a^2 + 2(b^2 + c^2)} + 1\right) + \left(\frac{b^2}{b^2 + 2(a^2 + c^2)} + 1\right) + \left(\frac{c^2}{c^2 + 2(a^2 + b^2)} + 1\right)$$

$$= \frac{2}{5}\cdot 5(a^2 + b^2 + c^2)\left(\frac{1}{a^2 + 2(b^2 + c^2)} + \frac{1}{b^2 + 2(a^2 + c^2)} + \frac{1}{c^2 + 2(a^2 + b^2)}\right).$$

Áp dụng bất đẳng thức Cô-si cho các bộ ba số dương $m, n, p$ và $\dfrac{1}{m}, \dfrac{1}{n}, \dfrac{1}{p}$ được

$$(m + n + p)\left(\frac{1}{m} + \frac{1}{n} + \frac{1}{p}\right) \ge 3\sqrt[3]{mnp}\cdot 3\sqrt[3]{\frac{1}{mnp}} = 9.$$

Suy ra $T + 3 \ge \dfrac{2}{5}\cdot 9 \Leftrightarrow T \ge \dfrac{3}{5}$. Đẳng thức xảy ra khi và chỉ khi $a = b = c$.

Vậy giá trị nhỏ nhất của $T$ là $\dfrac{3}{5}$ khi $a = b = c$.

**Nhận xét.** Một số bạn đã nêu ra bài toán tổng quát: *"Tìm giá trị nhỏ nhất của $T = \dfrac{a_1^2}{a_1^2 + (S - a_1)^2} + \dfrac{a_2^2}{a_2^2 + (S - a_2)^2} + \cdots + \dfrac{a_n^2}{a_n^2 + (S - a_n)^2}$, trong đó $S = a_1 + a_2 + \cdots + a_n$ và $a_1, a_2, \ldots, a_n$ là các số thực khác $0$ ($n \ge 3$)"* và tìm được $\min T = \dfrac{n}{n^2 - 2n + 2}$ khi $a_1 = a_2 = \cdots = a_n$. *(Rất nhiều bạn trên cả nước giải đúng bài toán này).*

*PHẠM THỊ BẠCH NGỌC*

---

## Bài T6/334

**Đề bài.** Đường tròn tâm $I$ nội tiếp tam giác $ABC$, tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $D, E, F$. Đường thẳng qua $A$ vuông góc với $IA$ cắt các đường thẳng $DE, DF$ tương ứng tại $M, N$. Đường thẳng qua $B$ vuông góc với $IB$ cắt các đường thẳng $EF, ED$ tương ứng tại $P, Q$. Đường thẳng qua $C$ vuông góc với $IC$ cắt các đường thẳng $FD, FE$ tương ứng tại $S, T$. Chứng minh rằng

$$MN + PQ + ST \ge AB + BC + CA.$$

**Lời giải.** Ta có $AE = AF$, $IE = IF$ suy ra $AI \perp EF$. Vì $AI \perp MN$ nên $MN \parallel EF$. Từ đó $\widehat{ANF} = \widehat{EFD}$. Mặt khác $\widehat{EFD} = \widehat{DEC} = \widehat{AEM}$ suy ra $\widehat{ANF} = \widehat{AEM}$ (1). Chứng minh tương tự cũng có $\widehat{AME} = \widehat{AFN}$ (2). Từ (1), (2) ta thấy $\triangle ANF \sim \triangle AEM$, dẫn đến $\dfrac{AN}{AE} = \dfrac{AF}{AM}$, hay

$$AM \cdot AN = AE \cdot AF = AE^2. \tag{*}$$

Từ (*), áp dụng bất đẳng thức giữa trung bình cộng và trung bình nhân cho hai số dương ta được

$$MN = AM + AN \ge 2\sqrt{AM \cdot AN} = 2AE = AE + AF.$$

Tương tự có $PQ \ge BD + BF$; $ST \ge CD + CE$. Do đó $MN + PQ + ST \ge AB + BC + CA$.

Đẳng thức xảy ra khi và chỉ khi

$$\begin{cases} AM = AN = AE = AF \\ BP = BQ = BD = BF \\ CS = CT = CD = DE \end{cases} \Leftrightarrow \wideparen{DE} = \wideparen{DF} = \wideparen{EF} \Leftrightarrow \triangle DEF \text{ đều} \Leftrightarrow \triangle ABC \text{ đều}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-t6-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T6/334">
  <figcaption>Hình vẽ Bài T6/334</figcaption>
</figure>

**Nhận xét.** Mấu chốt của bài toán là chứng minh $AM \cdot AN = AE \cdot AF$; $BP \cdot BQ = BF \cdot BD$; $CS \cdot CT = CD \cdot CE$. *(Các bạn có lời giải gọn và xét đúng điều kiện đẳng thức đến từ Hà Nội, Vĩnh Phúc, Phú Thọ, Hải Dương, Nam Định, Thanh Hóa, Quảng Trị, Đà Nẵng).*

*HỒ QUANG VINH*

---

## Bài T7/334

**Đề bài.** Cho tam giác $ABC$ vuông cân đáy $BC$. Tìm quỹ tích những điểm $M$ thỏa mãn điều kiện: $MB^2 - MC^2 = 2MA^2$.

**Lời giải.**

1. *Phần thuận.*
   - Nếu $M \equiv A$ hoặc $M \equiv C$ thì $MB^2 - MC^2 = 2MA^2$.
   - Nếu $M \neq A$ và $M \neq C$, thỏa mãn giả thiết. Vẽ $\triangle ABN = \triangle ACM$ sao cho $\widehat{MAN} = 90^\circ$.

   <figure class="thtt-fig">
     <img src="{{ '/public/thtt/338/figures/giai-t7-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/334">
     <figcaption>Hình vẽ Bài T7/334</figcaption>
   </figure>

   Ta có: $\triangle AMN$ vuông cân tại $A$ nên $\widehat{ANM} = 45^\circ$ (1). Mặt khác $MN^2 + NB^2 = 2MA^2 + MC^2$ và bằng $MB^2$ (gt). Từ đó $\triangle NMB$ vuông tại $N$ (2).

   Từ (1) và (2) ta có $\widehat{ANB} = 45^\circ$ (khi $M$ nằm khác phía với $B$ đối với $AC$) hoặc $\widehat{ANB} = 135^\circ$ (trong trường hợp ngược lại: điểm $M_1, N_1$ trên hình).

   Từ đó $N$ nằm trên đường tròn đi qua $A, B, C$. Suy ra $\widehat{AMC} = 45^\circ$ hoặc $\widehat{AMC} = 135^\circ$. Vậy $M$ thuộc cung chứa góc $45^\circ$ (khi $M$ nằm khác phía với $B$ đối với $AC$) hoặc cung chứa góc $135^\circ$ (trong trường hợp ngược lại), nghĩa là $M$ thuộc đường tròn tâm $O$ bán kính $OA$ với $\triangle OAC$ vuông cân tại $O$.

2. *Phần đảo.* Nếu $M \equiv A$ hoặc $M \equiv C$ thì $MB^2 - MC^2 = 2MA^2$. Lấy điểm $M$ bất kì thuộc đường tròn $(O; OA)$, $M \neq A$, $M \neq C$. $MC$ cắt đường tròn $(ABC)$ tại $N \neq C$.

   Ta có $\widehat{ANM} = \widehat{AMN} = 45^\circ$ nên $\triangle AMN$ vuông cân tại $A$. Suy ra $\widehat{NAB} = \widehat{MAC}$, $NA = MA$, $AB = AC$. Nên $\triangle ABN = \triangle ACM$. Vậy $\triangle BNM$ vuông tại $N$. Từ đó $2MA^2 + MC^2 = MN^2 + NB^2 = MB^2$ (đpcm).

3. *Kết luận.* Quỹ tích $M$ là đường tròn tâm $O$ là đỉnh tam giác vuông cân $OAC$ dựng ngoài $\triangle ABC$, bán kính $OA$.

**Nhận xét.** Một bài quỹ tích cần có đủ cả phần thuận và phần đảo, và lưu ý kết luận trọn đường tròn (không chỉ một cung chứa góc). *(Tòa soạn biểu dương các bạn giải tốt từ Phú Thọ, Hải Dương, Nam Định, Thanh Hóa, Nghệ An, Thừa Thiên – Huế, Đà Nẵng, Đắk Lắk).*

*VŨ KIM THỦY*

---

## Bài T8/334

**Đề bài.** Cho $n$ số dương khác nhau ($n \ge 4$). Chứng minh rằng bao giờ cũng chọn được ít nhất hai số sao cho tổng và hiệu của chúng không trùng với số nào trong $n - 2$ số còn lại.

**Lời giải.** *(Của bạn Trịnh Hà Linh, 10T, THPT chuyên Lam Sơn, Thanh Hóa)*

Ta chứng minh bằng phản chứng. Giả sử tồn tại $n$ số $a_1 < a_2 < \cdots < a_n$ sao cho tổng hoặc hiệu của hai số bất kì trùng với một trong $n - 2$ số còn lại.

Ta có $a_n + a_i > a_n$ ($i = 1, 2, \ldots, n - 1$) nên $a_n - a_i = a_j$ ($j \neq i, n$) (1). Vì $a_n - a_1 > a_n - a_2 > \cdots > a_n - a_{n-1}$ và $a_{n-1} > a_{n-2} > \cdots > a_1$ nên ta có

$$a_n - a_i = a_{n-i}, \quad \forall i = 1, 2, \ldots, n - 1. \tag{2}$$

a) Nếu $n = 2k$. Từ (2) suy ra $a_{2k} - a_k = a_k$. Mâu thuẫn với (1).

b) Nếu $n = 2k + 1$. Ta có $a_{n-1} + a_i > a_{n-1} + a_1 = a_n$ ($i = 2, 3, \ldots, n - 2$), do đó $a_{n-1} - a_i = a_j$ ($i = 2, 3, \ldots, n - 2$). Mà $a_{n-2} = a_n - a_2 > a_{n-1} - a_2 > \cdots > a_{n-1} - a_{n-2}$ và $a_{n-3} > a_{n-4} > \cdots > a_1$ nên suy ra

$$a_{n-1} - a_i = a_{n - 1 - i}. \tag{3}$$

Thay $n = 2k + 1$, $i = k$ ($k > 1$ do $n \ge 4$) vào (3) ta được $a_{2k} - a_k = a_k$. Vậy theo giả thiết phản chứng có $a_{2k} + a_k = a_j$. Nhưng lại có $a_{2k} + a_k > a_{2k} + a_1 = a_{2k+1} = a_n$ (do (2)). Ta có mâu thuẫn.

**Nhận xét.** Kết luận không đúng với $n = 3$, chẳng hạn xét bộ $\{1, 2, 3\}$. *(Các bạn có lời giải tốt đến từ Vĩnh Phúc, TP Hồ Chí Minh, Quảng Trị, Khánh Hòa, Đà Nẵng, Hưng Yên).*

*ĐẶNG HÙNG THẮNG*

---

## Bài T9/334

**Đề bài.** Chứng minh rằng tổng

$$S_n = \sum_{k=0}^{n} \frac{1}{C_n^k}$$

(trong đó $C_n^k$ là tổ hợp chập $k$ của $n$) có giới hạn khi $n$ tăng lên vô hạn và tìm giới hạn đó.

**Lời giải.** *(Của đa số các bạn)*

**Cách 1.** Ta có

$$S_{2n} = \sum_{k=0}^{2n} \frac{1}{C_{2n}^k} = 2\sum_{k=0}^{n-1} \frac{1}{C_{2n}^k} + \frac{1}{C_{2n}^n} = 2 + \frac{2}{C_{2n}^1} + 2\sum_{k=2}^{n-1} \frac{1}{C_{2n}^k} + \frac{1}{C_{2n}^n}.$$

Mặt khác, ứng với $2 \le k \le n$, thì $C_{2n}^k = \dfrac{(2n)!}{k!(2n - k)!} \ge n(2n - 1)$ nên

$$2 < S_{2n} \le 2 + \frac{2}{2n} + \frac{2(n - 2)}{n(2n - 1)} + \frac{1}{n(2n - 1)}, \quad \text{hay} \quad 2 < S_{2n} \le 2 + \frac{2}{2n} + \frac{2n - 3}{n(2n - 1)}.$$

Ta lại có $\lim\limits_{n \to \infty} \left(\dfrac{2}{2n} + \dfrac{2n - 3}{n(2n - 1)}\right) = 0$ nên $\lim\limits_{n \to \infty} S_{2n} = 2$.

Tương tự, từ hệ thức

$$S_{2n+1} = \sum_{k=0}^{2n+1} \frac{1}{C_{2n+1}^k} = 2\sum_{k=0}^{n} \frac{1}{C_{2n+1}^k} = 2 + \frac{2}{C_{2n+1}^1} + 2\sum_{k=2}^{n} \frac{1}{C_{2n+1}^k}.$$

Mặt khác, ứng với $2 \le k \le n$, thì $C_{2n+1}^k = \dfrac{(2n + 1)!}{k!(2n + 1 - k)!} \ge n(2n + 1)$ nên

$$2 < S_{2n+1} \le 2 + \frac{2}{2n + 1} + \frac{2(n - 1)}{n(2n + 1)}.$$

Ta lại có $\lim\limits_{n \to \infty} \left(\dfrac{2}{2n + 1} + \dfrac{2(n - 1)}{n(2n + 1)}\right) = 0$ nên $\lim\limits_{n \to \infty} S_{2n+1} = 2$. Từ đây suy ra đpcm.

**Cách 2.** Ta có $S_n = \sum\limits_{k=0}^{n} \dfrac{1}{C_n^k}$. Đặt $T_n = \sum\limits_{k=0}^{n} \dfrac{k + 1}{C_n^k}$.

Sử dụng hệ thức $C_n^k = C_n^{n-k}$, ta thu được

$$T_n = \frac{n + 1}{C_n^0} + \frac{n}{C_n^1} + \frac{n - 1}{C_n^2} + \cdots + \frac{1}{C_n^n}$$

và $2T_n = (n + 2)S_n$. Để ý rằng $\dfrac{k + 1}{C_n^k} = \dfrac{n + 1}{C_{n+1}^{k+1}}$, suy ra $T_n = (n + 1)(S_{n+1} - 1)$ và thế vào $2T_n = (n + 2)S_n$, ta nhận được

$$S_{n+1} = 1 + \frac{n + 2}{2(n + 1)}S_n.$$

Từ đây, dễ dàng kiểm tra $S_{n+1} < S_n \Leftrightarrow 1 + \dfrac{n + 2}{2(n + 1)}S_n < S_n \Leftrightarrow S_n > 2 + \dfrac{2}{n}$, điều này đúng (theo quy nạp với $n \ge 4$).

Vậy dãy số dương $(S_n)$ là dãy giảm (từ $n \ge 4$) nên có giới hạn $\lim\limits_{n \to \infty} S_n = a$. Ta thu được hệ thức

$$a = 1 + \frac{1}{2}a \Leftrightarrow a = 2.$$

*(Tòa soạn biểu dương nhiều bạn giải đúng đến từ Hưng Yên, TP Hồ Chí Minh, Hà Tây, Hà Nội, Vĩnh Phúc, Bình Phước, Thanh Hóa, Nghệ An, Đà Nẵng, Quảng Trị, Hải Dương, Quảng Bình, Quảng Nam, Cà Mau, Phú Yên, Hà Tĩnh).*

*NGUYỄN VĂN MẬU*

---

## Bài T10/334

**Đề bài.** Tìm giá trị nhỏ nhất của tổng:

$$P = \tan^2 x \cdot \tan^2 y + \tan^2 y \cdot \tan^2 z + \tan^2 z \cdot \tan^2 x$$

trong đó $x, y, z$ là ba số dương thỏa mãn các điều kiện:

$$x + y + z = \frac{\pi}{2}; \quad \cos(x - z) \le \frac{7}{5}\sin y; \quad \cos(x - y) \ge 3\sin z.$$

**Lời giải.** Đặt $a = \tan y \cdot \tan z$, $b = \tan z \cdot \tan x$, $c = \tan x \cdot \tan y$. Ta có $a, b, c > 0$ và do $\tan x = \cot(y + z) = \dfrac{1}{\tan(y + z)} = \dfrac{1 - \tan y \cdot \tan z}{\tan y + \tan z}$ suy ra $a + b + c = 1$ (1).

Chú ý: $\cos(x - z) \le \dfrac{7}{5}\sin y = \dfrac{7}{5}\cos(x + z)$ hay

$$5(\cos x \cos z + \sin x \sin z) \le 7(\cos x \cos z - \sin x \sin z) \Leftrightarrow 12\sin x \sin z \le 2\cos x \cos z$$

$$\Leftrightarrow \tan z \cdot \tan x \le \frac{1}{6}, \quad \text{tức là } b \le \frac{1}{6}. \tag{2}$$

Tương tự $\cos(x - y) \ge 3\sin z \Leftrightarrow c \ge \dfrac{1}{2}$ (3).

Do đó bài toán trên đưa về bài toán: *"Cho $a, b, c$ là ba số thực dương thỏa mãn các điều kiện (1), (2) và (3). Tìm giá trị nhỏ nhất của tổng $P = a^2 + b^2 + c^2$."*

Biến đổi ta có:

$$P = a^2 + b^2 + c^2 = \left(a^2 + \frac{1}{9}\right) + \left(b^2 + \frac{1}{36}\right) + \left(c^2 + \frac{1}{4}\right) - \frac{7}{18}$$

$$\ge \frac{2}{3}a + \frac{1}{3}b + c - \frac{7}{18} = \frac{2}{3}(a + b + c) + \frac{1}{3}c - \frac{1}{3}b - \frac{7}{18}$$

$$\ge \frac{2}{3}\cdot 1 + \frac{1}{3}\cdot\frac{1}{2} - \frac{1}{3}\cdot\frac{1}{6} - \frac{7}{18} = \frac{7}{18}.$$

Đẳng thức xảy ra khi và chỉ khi $a = \dfrac{1}{3}$, $b = \dfrac{1}{6}$, $c = \dfrac{1}{2} \Leftrightarrow \tan y \tan z = \dfrac{1}{3}$, $\tan z \tan x = \dfrac{1}{6}$, $\tan x \tan y = \dfrac{1}{2} \Leftrightarrow \tan x = \dfrac{1}{2}$, $\tan y = 1$, $\tan z = \dfrac{1}{3} \Leftrightarrow x = \alpha$ ($0 < \alpha < \dfrac{\pi}{2}$ mà $\tan \alpha = \dfrac{1}{2}$), $y = \dfrac{\pi}{4}$ và $z = \dfrac{\pi}{4} - \alpha$.

*(Tòa soạn tuyên dương các bạn có lời giải tốt đến từ Vĩnh Phúc, Hưng Yên, Hà Tây, Hà Nam, Thanh Hóa, Nghệ An, Đà Nẵng, TP Hồ Chí Minh, Đắk Lắk, Gia Lai).*

*NGUYỄN MINH ĐỨC*

---

## Bài T11/334

**Đề bài.** Gọi $d_a, d_b, d_c$ lần lượt là độ dài các đường phân giác trong xuất phát từ các đỉnh $A, B, C$ của tam giác $ABC$ và $p$ là nửa chu vi tam giác đó. Chứng minh rằng:

$$d_a \cos\frac{A}{2} + d_b \cos\frac{B}{2} + d_c \cos\frac{C}{2} \ge p(\cos A + \cos B + \cos C).$$

**Lời giải.** *(Của bạn Tô Ngọc Quang, 10T, THPT Sơn Tây, TX Sơn Tây, Hà Tây)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-t11-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T11/334">
  <figcaption>Hình vẽ Bài T11/334</figcaption>
</figure>

Ta có:

$$d_a \cos\frac{A}{2} = AA' \cos\frac{A}{2} \ge (AI + ID)\cos\frac{A}{2} = AE + ID\cos\frac{A}{2} = p - a + r\cos\frac{A}{2} \text{ (hình vẽ)}.$$

Tương tự, $d_b \cos\dfrac{B}{2} \ge p - b + r\cos\dfrac{B}{2}$, $d_c \cos\dfrac{C}{2} \ge p - c + r\cos\dfrac{C}{2}$.

Suy ra:

$$d_a \cos\frac{A}{2} + d_b \cos\frac{B}{2} + d_c \cos\frac{C}{2} \ge 3p - (a + b + c) + r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right)$$

$$= p + r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right). \tag{1}$$

Mặt khác, ta có:

$$p + r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \ge p(\cos A + \cos B + \cos C) \tag{2}$$

$$\Leftrightarrow p + r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \ge p\left(1 + \frac{r}{R}\right) \quad \text{(kết quả quen thuộc)}$$

$$\Leftrightarrow r\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right) \ge \frac{a + b + c}{2R}r$$

$$\Leftrightarrow \cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2} \ge \sin A + \sin B + \sin C. \tag{3}$$

Chú ý rằng:

$$\begin{cases} \dfrac{\sin B + \sin C}{2} \le \sin\dfrac{B + C}{2} = \cos\dfrac{A}{2} \\ \dfrac{\sin C + \sin A}{2} \le \sin\dfrac{C + A}{2} = \cos\dfrac{B}{2} \\ \dfrac{\sin A + \sin B}{2} \le \sin\dfrac{A + B}{2} = \cos\dfrac{C}{2} \end{cases}$$

Suy ra (3) đúng $\Rightarrow$ (2) đúng. Từ (1), (2) suy ra:

$$d_a \cos\frac{A}{2} + d_b \cos\frac{B}{2} + d_c \cos\frac{C}{2} \ge p(\cos A + \cos B + \cos C). \tag{*}$$

Đẳng thức xảy ra ở (*) $\Leftrightarrow \triangle ABC$ đều.

**Nhận xét.** Một vài bạn nhận thấy (*) tương đương với $\cos A + \cos B + \cos C \le 3 - \left(\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b}\right)$ nhưng lại lập luận sai chiều bất đẳng thức. *(Tòa soạn biểu dương các bạn có lời giải tốt từ Hà Tĩnh, Quảng Ngãi, Hà Nội, Thanh Hóa, Hải Dương, Nghệ An).*

*NGUYỄN MINH HÀ*

---

## Bài T12/334

**Đề bài.** Cho tam giác $ABC$ vuông ở $A$ và $M$ là trung điểm của $BC$. Trên đường thẳng $d$ qua $M$ vuông góc với mặt phẳng $(ABC)$ lấy điểm $S$ ($S$ khác $M$). Mặt phẳng $(Q)$ qua $BC$ vuông góc với mặt phẳng $(SAB)$, cắt $SA$ tại $D$. Hãy xác định vị trí của điểm $S$ trên đường thẳng $d$ sao cho tứ diện $ABCD$ có thể tích lớn nhất.

**Lời giải.** *(Dựa theo Vũ Mạnh Tuấn, 12 Toán, THPT chuyên Hưng Yên).*

Đặt $AC = b$, $AB = c$, $SM = x$, gọi góc phẳng nhị diện cạnh $AB$ của nửa $\text{mp}(ABS)$ và nửa $\text{mp}(ABC)$ là $\alpha$. Do $\triangle ABC$ vuông ở $A$ nên $MA = MB = MC$, từ đó suy ra $SA = SB = SC$. Gọi $N$ là trung điểm cạnh $AB$; ta có $NM \parallel AC$, $NM = \dfrac{1}{2}AC = \dfrac{b}{2}$ và $SN \perp AB$, $NM \perp AB$. Do đó $\widehat{SNM} = \alpha$. Vì $\alpha < 90^\circ$ và $(BCD) \perp (SAB)$ với $BD$ là giao tuyến của hai mặt phẳng $(BCD)$ và $(SAB)$ nên $D$ thuộc đoạn $SA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-t12-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/334">
  <figcaption>Hình vẽ Bài T12/334</figcaption>
</figure>

Trong mặt phẳng $(BCD)$ dựng $CK \perp BD$ tại $K$; thế thì $CK \perp \text{mp}(SAB)$ và do đó $CK \perp AB$, $CK \perp AK$. Lại vì $AB \perp AC$ nên $AB \perp \text{mp}(ACK)$ và do đó $AB \perp AK$, suy ra $AK \parallel NS$ và $\widehat{KAC} = \alpha$, $\triangle ACK$ vuông ở $K$. Từ đó ta được $\triangle SNM \sim \triangle CAK$ trong đó $\widehat{SMN} = \widehat{CKA} = 90^\circ$, $SN \parallel KA$, $MN \parallel CA$ và $\widehat{SNM} = \widehat{CAK} = \alpha$. Từ hai tam giác vuông đồng dạng này ta được hệ thức:

$$\frac{SN}{CA} = \frac{NM}{AK} \quad \text{hay là} \quad AK \cdot SN = CA \cdot NM = \frac{1}{2}b^2. \tag{1}$$

Gọi $P$ là giao điểm của $SN$ và $BD$; thế thì do $NP \parallel AK$ nên ta có:

$$NP = \frac{1}{2}AK \tag{2} \quad \text{và} \quad \frac{SD}{DA} = \frac{SP}{KA},$$

hay là $\dfrac{SD}{DA} = \dfrac{SN - (AK/2)}{AK}$, và do đó ta được:

$$\frac{SD}{DA} = \frac{SN}{AK} - \frac{1}{2}. \tag{3}$$

Lại từ (1) ta có:

$$\frac{SN}{AK} = \frac{SN^2}{AK \cdot SN} = \frac{MN^2 + x^2}{b^2 / 2} = \frac{1}{2} + \frac{2x^2}{b^2}. \tag{4}$$

Đối chiếu (3) và (4), ta được:

$$\frac{SD}{DA} + 1 = \frac{SA}{DA} = \frac{2x^2}{b^2} + 1 = \frac{2x^2 + b^2}{b^2}. \tag{5}$$

Mặt khác, dễ thấy rằng:

$$\frac{v(ABCD)}{v(ABCS)} = \frac{DA}{SA}. \tag{6}$$

Từ (5) và (6) ta được:

$$v(ABCD) = v(SABC)\cdot\frac{b^2}{2x^2 + b^2}, \quad \text{hay là} \quad v(ABCD) = \frac{bcx}{6}\cdot\frac{b^2}{2x^2 + b^2} = \frac{b^2 c}{6}\cdot\frac{bx}{(x\sqrt{2})^2 + b^2} \le \frac{b^2 c}{6}\cdot\frac{bx}{2bx\sqrt{2}}$$

(suy từ BĐT $(x\sqrt{2})^2 + b^2 \ge 2b(x\sqrt{2})$). Vậy $v(ABCD) \le \dfrac{1}{24}b^2 c\sqrt{2}$.

Đẳng thức xảy ra khi và chỉ khi $x\sqrt{2} = b$, hay là $x = \dfrac{b\sqrt{2}}{2}$.

Tóm lại: Thể tích tứ diện $ABCD$ đạt cực đại $v_{\max} = \dfrac{\sqrt{2}}{24}b^2 c$ khi và chỉ khi $S$ là một trong hai điểm trên đường thẳng $d$ đối xứng nhau qua điểm $M$ sao cho đoạn thẳng $MS$ có độ dài bằng đường chéo của hình vuông có cạnh bằng $\dfrac{b}{2}$.

**Nhận xét.**
1. Đa số các bạn giải ngắn gọn hơn bằng định lí Mê-nê-la-uýt cho $\triangle SAN$ và cát tuyến $BPD$: $\dfrac{BA}{BN}\cdot\dfrac{PN}{PS}\cdot\dfrac{DS}{DA} = 1$, kết hợp $\dfrac{SP}{PN} = \dfrac{SM^2}{MN^2} = \dfrac{4x^2}{b^2}$ suy ra (5).
2. Bạn Trịnh Văn Nam (12A1, THPT Phan Bội Châu, Nghệ An) tổng quát hóa khi thay trung điểm $M$ bởi điểm $M$ thuộc $BC$ với $\dfrac{MB}{MC} = k$ ($k > 0$), được $v(ABCD) \le \dfrac{b^2 c\sqrt{k(k + 1)}}{12(k + 1)}$, đạt dấu bằng khi $SM = b\sqrt{\dfrac{k}{k + 1}}$. *(Nhiều bạn khác có lời giải gọn gàng từ Vĩnh Phúc, Sơn La, Nam Định, Hải Phòng, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Trị, Thừa Thiên – Huế, Đà Nẵng, Quảng Ngãi, An Giang, Bà Rịa – Vũng Tàu).*

*NGUYỄN ĐĂNG PHÁT*

---

## Bài L1/334

*(Trong bản in gốc ghi nhầm là Bài L1/234)*

**Đề bài.** Một quả cầu bán kính $R$ lăn trên một cầu thang, bề rộng và chiều cao của các bậc thang đều bằng $a$ (hình vẽ). Va chạm của quả cầu với các bậc thang là không đàn hồi. Quả cầu sẽ đạt được vận tốc lớn nhất bằng bao nhiêu khi chiều dài cầu thang là đủ lớn. Biết $a$ khá nhỏ so với $R$ và bỏ qua ma sát.

**Lời giải.** Sau khi va chạm với bậc thang ở điểm $A$, vận tốc $\vec{v}$ của quả cầu hướng vuông góc với bán kính $OA$ (xem hình vẽ). Trong chuyển động tiếp theo của nó, khối tâm quả cầu sẽ chuyển động theo đường tròn bán kính $R$ với tâm ở điểm $A$ (do $R \gg a$) và tới khi nó va chạm lần nữa với bậc thang thì khối tâm rơi xuống được một độ cao là $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-l1-334.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/334">
  <figcaption>Hình vẽ Bài L1/334</figcaption>
</figure>

Tại thời điểm mà quả cầu va chạm với bậc thang tại $B$, vận tốc $v_1$ của khối tâm được xác định bởi:

$$\frac{mv^2}{2} + mga = \frac{mv_1^2}{2} \Rightarrow v_1 = \sqrt{v^2 + 2ga}.$$

Vì va chạm không đàn hồi nên chỉ có thành phần vận tốc của quả cầu vuông góc với bán kính là được bảo toàn. Với vận tốc trung bình không đổi của quả cầu thành phần đó phải bằng $v$, nghĩa là $v_1 \cos\alpha = v$. Từ đó

$$v = \sqrt{v^2 + 2ga}\cos\alpha. \tag{1}$$

Nhưng vì $a \ll R$ nên $\sin\alpha = \dfrac{a\sqrt{2}}{R} \Rightarrow \cos\alpha = \sqrt{1 - \dfrac{2a^2}{R^2}}$. Thay vào (1) ta được:

$$v = \sqrt{\frac{(R^2 - 2a^2)}{a}\cdot g} \approx \sqrt{g\frac{R^2}{a}}.$$

Vậy $v_{\max} \approx R\sqrt{\dfrac{g}{a}}$.

*(Các bạn có lời giải và đáp số đúng đến từ Vĩnh Phúc, Bắc Ninh, Tiền Giang, TP Hồ Chí Minh, Thái Nguyên, Hải Dương).*

*MAI ANH*

---

## Bài L2/334

**Đề bài.** Một bộ nguồn gồm $x = 16$ nguồn điện được mắc thành $m$ dãy song song, mỗi dãy có $n$ nguồn mắc nối tiếp. Suất điện động của mỗi nguồn là $E_1 = 12\text{ V}$ và điện trở trong $r_1 = 2\ \Omega$. Dùng bộ nguồn này để cung cấp điện cho một bộ đèn gồm $y = 12$ đèn được mắc thành $p$ dãy song song, mỗi dãy có $q$ đèn mắc nối tiếp. Trên mỗi đèn có ghi $9\text{ V} - 18\text{ W}$. Hãy chỉ ra:

a) Các cách mắc nguồn (tìm $m, n$) và các cách mắc bóng đèn tương ứng (tìm $p, q$) để các đèn sáng bình thường.

b) Hiệu suất của bộ nguồn không đổi với các cách mắc trên.

**Lời giải.**

a) Cường độ dòng điện định mức của mỗi đèn: $I_\text{đ} = \dfrac{P_\text{đ}}{U_\text{đ}} = \dfrac{18}{9} = 2\text{ A}$. Cường độ dòng điện mạch chính: $I = pI_\text{đ} = 2p$. Suất điện động và điện trở trong của bộ $x$ nguồn là: $E = nE_1 = 12n$; $r = \dfrac{nr_1}{m} = \dfrac{2n}{m}$. Xét hai điểm $A, B$ như trên hình vẽ:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/338/figures/giai-l2-334.svg' | relative_url }}" alt="Hình vẽ mạch điện Bài L2/334">
  <figcaption>Sơ đồ mạch điện Bài L2/334</figcaption>
</figure>

$$U_{AB} = qU_\text{đ} = 9q; \quad \text{mặt khác} \quad U_{AB} = E - Ir = 12n - \frac{4pn}{m}.$$

Từ đó $12n - \dfrac{4pn}{m} = 9q$. Vì $pq = 12$ và $mn = 16$ nên ta có phương trình:

$$p^2 n^2 - 48pn + 432 = 0.$$

Suy ra $n = \dfrac{24p \pm 12p}{p^2}$. PT có $2$ nghiệm: $n_1 = \dfrac{36}{p} = 3\cdot\dfrac{12}{p} = 3q$ và $n_2 = \dfrac{12}{p} = q$. Vì $n$ là ước số của $x = 16$ mà $q$ phải là số nguyên nên chỉ có nghiệm $n = q$. Mặt khác $q$ lại phải là ước của $12$ nên $n = q$ chỉ có thể nhận các trị số $n = q = 1; 2; 4$.

Từ đó suy ra $3$ cặp $(m, n)$ là $(16; 1)$, $(8; 2)$, $(4; 4)$ và $3$ cặp tương ứng của $(p, q)$ là $(12; 1)$, $(6; 2)$, $(3; 4)$.

b) Hiệu suất của bộ nguồn là:

$$H = \frac{U_{AB}}{E} = \frac{9q}{12n} = \frac{3}{4} = 75\%,$$

chứng tỏ hiệu suất bộ nguồn không đổi với ba cách mắc trên.

*(Tòa soạn biểu dương nhiều bạn có lời giải gọn và đúng trên cả nước).*

*MAI ANH*
