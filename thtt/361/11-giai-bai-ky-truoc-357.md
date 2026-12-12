---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 357)"
slug: "11-giai-bai-ky-truoc-357"
section: "Giải bài kì trước"
author: "Tòa soạn THTT"
issue: 361
month: "07"
year: 2007
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/361/11-giai-bai-ky-truoc-357/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/357

*Cho hai bình, mỗi bình có dung tích $1$ lít. Bình thứ nhất đựng đầy nước và bình thứ hai không đựng gì cả. Ban đầu, người ta rót $\dfrac{1}{2}$ lượng nước trong bình thứ nhất sang bình thứ hai, tiếp đó lại rót $\dfrac{1}{3}$ lượng nước trong bình thứ hai sang bình thứ nhất, sau đó lại rót $\dfrac{1}{4}$ lượng nước có trong bình thứ nhất sang bình thứ hai và quá trình này tiếp tục: $\dfrac{1}{5}, \dfrac{1}{6}, \dfrac{1}{7}, \dots$ Hỏi cứ rót đi, rót lại như thế thì sau lần rót thứ $2007$ có bao nhiêu nước trong mỗi bình?*

**Lời giải.** Ta có số nước trong mỗi bình như sau:

- *Lần 1:* Bình thứ nhất có $\dfrac{1}{2}$ ($l$), bình thứ hai có $\dfrac{1}{2}$ ($l$).
- *Lần 2:* Bình thứ nhất có $\dfrac{1}{2} + \dfrac{1}{3} \cdot \dfrac{1}{2} = \dfrac{2}{3}$ ($l$), bình thứ hai có $1 - \dfrac{2}{3} = \dfrac{1}{3}$ ($l$).
- *Lần 3:* Bình thứ nhất có $\dfrac{2}{3} - \dfrac{1}{4} \cdot \dfrac{2}{3} = \dfrac{1}{2}$ ($l$), bình thứ hai có $1 - \dfrac{1}{2} = \dfrac{1}{2}$ ($l$).

Nếu tính tiếp, ta thấy lượng nước trong bình thứ nhất sau lần rót thứ $5, 7, \dots$ đều là $\dfrac{1}{2}$ ($l$).

*Dự đoán:* Lượng nước trong bình thứ nhất sau mỗi lần rót thứ lẻ là $\dfrac{1}{2}$ ($l$).

Thật vậy, giả sử sau lần rót thứ $2n - 1$ ($n \in \mathbb{N}, n \ge 1$), trong mỗi bình có $\dfrac{1}{2}$ ($l$). Thế thì sau lần rót thứ $2n$, trong bình thứ nhất có

$$\frac{1}{2} + \frac{1}{2n+1} \cdot \frac{1}{2} = \frac{n+1}{2n+1} \text{ ($l$)}.$$

Sau lần rót thứ $2n+1$, trong bình thứ nhất có

$$\frac{n+1}{2n+1} - \frac{1}{2n+2} \cdot \frac{n+1}{2n+1} = \frac{n+1}{2n+1}\left(1 - \frac{1}{2n+2}\right) = \frac{1}{2} \text{ ($l$)}.$$

Điều dự đoán trên đã được chứng minh. Vậy sau lần rót thứ $2007$, số nước trong mỗi bình là $\dfrac{1}{2}$ lít. $\square$

*Nhận xét (Nguyễn Anh Dũng).* Hầu hết các bạn đều từ một số lần rót đầu rút ra nhận xét tổng quát mà không chứng minh quy nạp; làm như vậy là không chặt chẽ. Nhiều bạn ở Hà Nội, Vĩnh Phúc, Hà Nam, Nam Định, Hải Phòng, Hà Tĩnh, Bạc Liêu đã gửi lời giải tốt.

### Bài T2/357

*Cho tam giác $ABC$ vuông tại $A$. Gọi $I$ là giao điểm các đường phân giác trong; $E, F$ lần lượt là hình chiếu của $A$ trên $BI, CI$ (đề gốc in nhầm $CE$, cần sửa thành $CI$). Chứng minh rằng $2EF^2 = AI^2$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-t2-357.svg' | relative_url }}" alt="Hình vẽ lời giải bài T2/357">
  <figcaption>Hình vẽ bài T2/357</figcaption>
</figure>

**Lời giải.** Trong các tam giác vuông $IAE, IAF$ ta có

$$\begin{cases} \widehat{IAE} + \widehat{AIE} = 90^\circ \\ \widehat{IAF} + \widehat{AIF} = 90^\circ \end{cases} \implies \begin{cases} \widehat{IAE} + \widehat{IBA} + \widehat{IAB} = 90^\circ \\ \widehat{IAF} + \widehat{ICA} + \widehat{IAC} = 90^\circ \end{cases}$$

$$\implies \begin{cases} \widehat{IAE} + \dfrac{1}{2}\widehat{CBA} + 45^\circ = 90^\circ \\[6pt] \widehat{IAF} + \dfrac{1}{2}\widehat{BCA} + 45^\circ = 90^\circ \end{cases}$$

$$\implies \widehat{IAE} + \widehat{IAF} + \frac{1}{2}(\widehat{CBA} + \widehat{BCA}) = 90^\circ \implies \widehat{EAF} + 45^\circ = 90^\circ \implies \widehat{EAF} = 45^\circ \qquad (1)$$

Gọi $O$ là trung điểm của $AI$. Vì $\widehat{IEA} = \widehat{IFA} = 90^\circ$ nên ta có $OE = OA$ và $OF = OA$. Do đó các tam giác $OAE, OAF$ cân tại $O$. Vậy

$$\widehat{EOF} = \widehat{EOI} + \widehat{FOI} = 2\widehat{EAO} + 2\widehat{FAO} = 2\widehat{EAF} = 90^\circ \quad (\text{theo (1)}).$$

Suy ra tam giác $OEF$ vuông cân tại $O$. Từ đó

$$EF^2 = OE^2 + OF^2 = 2OI^2 = \frac{1}{2} AI^2 \quad \left(\text{vì } OE = OF = OI = \frac{1}{2} AI\right) \implies 2EF^2 = AI^2. \quad \square$$

*Nhận xét (Nguyễn Minh Hà).* Tất cả các bạn đều nhận thấy đề bài không chuẩn ($CE$ cần sửa thành $CI$). Đối với học sinh lớp 7, đây là bài toán khó. Các bạn ở Vĩnh Phúc, Thái Bình, Nghệ An, TP. Hồ Chí Minh, Phú Yên có lời giải đúng.

### Bài T3/357

*Tìm tất cả các tập hợp hữu hạn $A$ ($A \subset \mathbb{N}^*$) sao cho tồn tại tập hợp hữu hạn $B$ ($B \subset \mathbb{N}^*$) thỏa mãn $A \subset B$ và tổng các số của tập hợp $B$ bằng tổng bình phương các số của tập hợp $A$.*

**Lời giải.** Gọi $m$ là số lớn nhất trong $A$. Ta xét ba trường hợp:

1) $m = 1$. Khi đó $A = \{1\}$. Ta chọn $B = \{1\}$, yêu cầu bài toán được thỏa mãn.

2) $m = 2$. Trong trường hợp này ta có hoặc $A = \{2\}$ hoặc $A = \{1; 2\}$.
   - Xét $A = \{2\}$. Khi đó $\displaystyle\sum_{x \in A} x^2 = 4$. Nếu tồn tại tập $B$ thỏa mãn các điều kiện của bài toán thì $\displaystyle\sum_{x \in B \setminus A} x = 4 - 2 = 2$. Từ đó $B \setminus A = \{2\}$, mâu thuẫn vì $2 \in A$.
   - Xét $A = \{1; 2\}$. Tương tự như trên ta cũng chứng minh được rằng không tồn tại tập $B$ thỏa mãn các điều kiện của bài toán.

3) $m > 2$. Xét số $y = \displaystyle\sum_{x \in A} (x^2 - x)$. Ta có

$$y = \sum_{x \in A} (x^2 - x) \ge m^2 - m = m(m - 1) \ge 2m > m.$$

Như thế $y \notin A$. Xét tập hợp $B = A \cup \{y\}$. Ta có

$$\sum_{x \in B} x = \left(\sum_{x \in A} x\right) + y = \sum_{x \in A} x^2,$$

do đó tập $B$ thỏa mãn yêu cầu bài toán.

Vậy tất cả các tập hợp $A$ thỏa mãn đề bài là $A = \{1\}$ hoặc $A$ là tập hữu hạn tùy ý mà phần tử lớn nhất của nó lớn hơn $2$. $\square$

*Nhận xét (Nguyễn Xuân Bình).* Bài toán hay và khó về lập luận logic; một số bạn xét đủ ba trường hợp nhưng khi kết luận lại bỏ sót $A = \{1\}$. Các bạn Vũ Đình Long (Nghệ An) và Phạm Quang Thịnh (Phú Yên) có lời giải đúng.

### Bài T4/357

*Chứng minh rằng với mỗi số tự nhiên $n$ ($n \ge 2$) ta có*

$$1 + \sqrt{1 + \frac{4}{3!}} + \sqrt[3]{1 + \frac{9}{4!}} + \dots + \sqrt[n]{1 + \frac{n^2}{(n+1)!}} < n + \frac{1}{2}$$

*trong đó kí hiệu $n! = 1 \cdot 2 \cdot 3 \cdots n$.*

**Lời giải.** Trước hết, nhận xét rằng với $x > 0$ và $k \in \mathbb{N}^*$ ($k \ge 2$) luôn có

$$(1 + x)^k > 1 + kx \qquad (1)$$

Thật vậy, với $k = 2$ ta có $(1+x)^2 = 1 + 2x + x^2 > 1 + 2x$. Giả sử (1) đúng với $k$ ($k \ge 2$), tức là $(1+x)^k > 1 + kx$. Khi đó

$$(1+x)^{k+1} = (1+x)^k(1+x) > (1+kx)(1+x) = 1 + (k+1)x + kx^2 > 1 + (k+1)x.$$

Theo nguyên lí quy nạp thì (1) đúng với mọi số tự nhiên $k \ge 2$. Từ (1) suy ra $\sqrt[k]{1 + kx} < 1 + x$.

Với $x = \dfrac{k}{(k+1)!}$, ta có

$$\sqrt[k]{1 + \frac{k^2}{(k+1)!}} < 1 + \frac{k}{(k+1)!} = 1 + \frac{1}{k!} - \frac{1}{(k+1)!} \qquad (2)$$

Gọi $P$ là vế trái của BĐT cần chứng minh và vận dụng BĐT (2) với $k = 2, 3, \dots, n$ cho $n-1$ số hạng của $P$, ta có

$$P < 1 + \left(1 + \frac{1}{2!} - \frac{1}{3!}\right) + \left(1 + \frac{1}{3!} - \frac{1}{4!}\right) + \dots + \left(1 + \frac{1}{n!} - \frac{1}{(n+1)!}\right) = n + \frac{1}{2} - \frac{1}{(n+1)!} < n + \frac{1}{2}. \quad \square$$

*Nhận xét (Phạm Thị Bạch Ngọc).* Nhiều bạn dùng BĐT Cauchy cho $k$ số hoặc dùng BĐT Bernoulli mà không chứng minh — điều này vượt quá chương trình THCS. Nhiều học sinh ở Bắc Ninh, Vĩnh Phúc, Nam Định, Hà Nam, Thanh Hóa, Nghệ An, TP. Hồ Chí Minh, Cần Thơ gửi lời giải tốt.

### Bài T5/357

*Cho hình vuông $ABCD$ nội tiếp đường tròn $(O)$. Trên cung nhỏ $\widehat{BC}$ lấy điểm $M$ bất kì ($M$ khác $B, C$). Các đường thẳng $CM$ và $DB$ cắt nhau tại điểm $E$; các đường thẳng $DM$ và $AB$ cắt nhau tại điểm $F$. Chứng minh rằng hai tam giác $ABE$ và $DOF$ có diện tích bằng nhau.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-t5-357.svg' | relative_url }}" alt="Hình vẽ lời giải bài T5/357">
  <figcaption>Hình vẽ bài T5/357</figcaption>
</figure>

**Lời giải.**

- **Cách 1.** Ta có $\widehat{ABD} = \widehat{CMD} = 45^\circ$. Suy ra $\widehat{EBF} = \widehat{FME} = 45^\circ$, nên tứ giác $MBEF$ nội tiếp được. Từ đó

$$\widehat{BEF} = 180^\circ - \widehat{BMF} = 90^\circ.$$

Như vậy tam giác $BEF$ vuông cân tại $E$. Ta có $BE = EF$ nên

$$\frac{1}{2} \times OA \times BE = \frac{1}{2} \times OD \times EF.$$

Vậy hai tam giác $ABE$ và $DOF$ có diện tích bằng nhau.

- **Cách 2.** Ta có $\text{sđ}\widehat{BEM} = \dfrac{1}{2}(\text{sđ}\widehat{CD} - \text{sđ}\widehat{BM}) = 45^\circ - \dfrac{\text{sđ}\widehat{BM}}{2}$. Tương tự $\text{sđ}\widehat{BFM} = 45^\circ - \dfrac{\text{sđ}\widehat{BM}}{2}$. Nên $\widehat{BEM} = \widehat{BFM}$, hay tứ giác $BMFE$ nội tiếp được. Từ đó $\widehat{BEF} = 180^\circ - \widehat{BMF} = 90^\circ$.

Mặt khác $\widehat{EBF} = \widehat{ABD} = 45^\circ$ nên tam giác $BEF$ vuông cân tại $E$. Kẻ $EH \perp BF$. Ta có

$$\frac{1}{2} \times AB \times EH = \frac{1}{2} \times \sqrt{2} \times OD \times \frac{EF}{\sqrt{2}} = \frac{1}{2} \times OD \times EF. \quad \square$$

*Nhận xét (Vũ Kim Thủy).* Nhiều bạn giải bài này rất dài, thậm chí dùng hàm số lượng giác. Các bạn ở Phú Thọ, Vĩnh Phúc, Hải Dương, Bắc Ninh, Hà Nội, Nam Định, Thanh Hóa, Nghệ An, Quảng Ngãi, Phú Yên có lời giải tốt.

### Bài T6/357

*Chứng minh rằng với mỗi cặp số nguyên dương $n$ và $k$, số $(\sqrt{n} - 1)^k$ được biểu diễn dưới dạng $\sqrt{a_k} - \sqrt{a_k - (n-1)^k}$ với $a_k \in \mathbb{N}^*$.*

**Lời giải.** Từ công thức khai triển nhị thức Newton, ta có

$$(1 - \sqrt{n})^k = A - B\sqrt{n}, \qquad (1 + \sqrt{n})^k = A + B\sqrt{n} \quad \text{với } A, B \in \mathbb{N}^*.$$

Từ đó

$$A^2 - B^2 n = (1 - \sqrt{n})^k (1 + \sqrt{n})^k = \left((1 - \sqrt{n})(1 + \sqrt{n})\right)^k = (-1)^k (n - 1)^k.$$

Có hai trường hợp cần xét:

- *Trường hợp 1 ($k$ chẵn):* Lúc này $A^2 - B^2 n = (n-1)^k$, suy ra $B^2 n = A^2 - (n-1)^k$. Do đó

$$(\sqrt{n} - 1)^k = A - B\sqrt{n} = \sqrt{A^2} - \sqrt{B^2 n} = \sqrt{A^2} - \sqrt{A^2 - (n-1)^k}.$$

Chọn $a_k = A^2 \in \mathbb{N}^*$, khẳng định được chứng minh.

- *Trường hợp 2 ($k$ lẻ):* Khi đó $A^2 - B^2 n = -(n-1)^k$, suy ra $A^2 = B^2 n - (n-1)^k$. Vậy

$$(\sqrt{n} - 1)^k = -(1 - \sqrt{n})^k = B\sqrt{n} - A = \sqrt{B^2 n} - \sqrt{A^2} = \sqrt{B^2 n} - \sqrt{B^2 n - (n-1)^k}.$$

Chọn $a_k = B^2 n \in \mathbb{N}^*$, khẳng định được chứng minh.

Tóm lại, từ hai trường hợp trên ta thấy số $(\sqrt{n} - 1)^k$ luôn biểu diễn được dưới dạng $\sqrt{a_k} - \sqrt{a_k - (n-1)^k}$ với $a_k \in \mathbb{N}^*$. $\square$

*Nhận xét (Hồ Quang Vinh).* Bạn Nguyễn Đức Công (10A1, THPT Đô Lương I, Nghệ An) chỉ ra bài T6/357 là trường hợp riêng của bài toán 5, trang 31 sách *Tuyển chọn theo chuyên đề Toán học và Tuổi trẻ*, Quyển 2 (với $a = 1, k = n - 1, n = k, m + k^n = a_k$). Nhiều bạn ở Hà Nội, Vĩnh Phúc, Hải Phòng, Bắc Ninh, Hòa Bình, Nghệ An, Hà Tĩnh, Đà Nẵng, Bình Định, Bà Rịa – Vũng Tàu có lời giải tốt.

### Bài T7/357

*Cho tam giác $ABC$. Chứng minh rằng*

$$\frac{3\sqrt{3}}{2\cos\dfrac{A}{2}\cos\dfrac{B}{2}\cos\dfrac{C}{2}} + 8\sin\frac{A}{2}\sin\frac{B}{2}\sin\frac{C}{2} \ge 5 \qquad (1)$$

*Đẳng thức xảy ra khi nào?*

**Lời giải.** Kí hiệu

$$f(A, B, C) = 3\sqrt{3} + 2\sin A \sin B \sin C - 10\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}.$$

Bất đẳng thức (1) tương đương với $f(A, B, C) \ge 0$ (2). Do vai trò của $A, B, C$ như nhau nên không mất tính tổng quát giả thiết $C \le \dfrac{\pi}{3}$. Ta có

$$\begin{aligned}
f(A, B, C) - f\left(\frac{A+B}{2}, \frac{A+B}{2}, C\right) &= \left(2\sin A\sin B - 2\sin^2\frac{A+B}{2}\right)\sin C \\
&\quad - 5\left(2\cos\frac{A}{2}\cos\frac{B}{2} - 2\cos^2\frac{A+B}{4}\right)\cos\frac{C}{2} \\
&= \big(\cos(A-B) - \cos(A+B) + \cos(A+B) - 1\big) \cdot 2\sin\frac{C}{2}\cos\frac{C}{2} \\
&\quad - 5\left(\cos\frac{A-B}{2} + \cos\frac{A+B}{2} - \cos\frac{A+B}{2} - 1\right)\cos\frac{C}{2} \\
&= \cos\frac{C}{2}\left(\cos\frac{A-B}{2} - 1\right)\left(4\left(\cos\frac{A-B}{2} + 1\right)\sin\frac{C}{2} - 5\right) \qquad (3)
\end{aligned}$$

Chú ý $0 < C \le \dfrac{\pi}{3}$, suy ra

$$4\left(\cos\frac{A-B}{2} + 1\right)\sin\frac{C}{2} \le 4 \cdot 2 \cdot \sin\frac{\pi}{6} = 4 < 5.$$

Do đó từ (3) suy ra

$$f(A, B, C) \ge f\left(\frac{A+B}{2}, \frac{A+B}{2}, C\right) \qquad (4)$$

Đẳng thức xảy ra khi và chỉ khi $A = B$. Tiếp theo ta chứng minh $f\left(\dfrac{A+B}{2}, \dfrac{A+B}{2}, C\right) \ge 0$.

Đặt $x = \sin\dfrac{C}{2}$. Vì $0 < C \le \dfrac{\pi}{3} \implies 0 < x \le \dfrac{1}{2}$. Ta có

$$\begin{aligned}
f\left(\frac{A+B}{2}, \frac{A+B}{2}, C\right) &= 3\sqrt{3} + 2\sin^2\frac{A+B}{2}\sin C - 10\cos^2\frac{A+B}{4}\cos\frac{C}{2} \\
&= 3\sqrt{3} + 2\cos^2\frac{C}{2} \cdot 2\sin\frac{C}{2}\cos\frac{C}{2} - 5\left(\cos\frac{A+B}{2} + 1\right)\cos\frac{C}{2} \\
&= 3\sqrt{3} + \sqrt{1-x^2}\big(4x(1-x^2) - 5(x+1)\big) = 3\sqrt{3} - g(x) \qquad (5)
\end{aligned}$$

trong đó $g(x) = \sqrt{1-x^2}(4x^3 + x + 5)$. Lại chú ý

$$\begin{aligned}
\sqrt{1-x^2}\,g'(x) &= (1-x^2)(12x^2+1) - x(4x^3+x+5) \\
&= -16x^4 + 10x^2 - 5x + 1 = (10x^2 - 5x) + (1 - (2x)^4) \\
&= (2x-1)(5x - 1 - 2x - 4x^2 - 8x^3) = (2x-1)(-x - (2x-1)^2 - 8x^3) > 0
\end{aligned}$$

với mọi $0 < x < \dfrac{1}{2}$. Như vậy hàm số $g(x)$ đồng biến thực sự trên $\left(0; \dfrac{1}{2}\right]$. Bởi vậy với mọi $0 < x \le \dfrac{1}{2}$, ta có

$$g(x) \le g\left(\frac{1}{2}\right) = \sqrt{\frac{3}{4}} \cdot 6 = 3\sqrt{3}.$$

Do đó theo (5) thì $f\left(\dfrac{A+B}{2}, \dfrac{A+B}{2}, C\right) = 3\sqrt{3} - g(x) \ge 0$. Kết hợp với (4) ta có $f(A, B, C) \ge 0$, tức là BĐT (1) đúng. Đẳng thức xảy ra khi và chỉ khi $A = B$ và $x = \dfrac{1}{2}$, tức là $\triangle ABC$ đều. $\square$

*Nhận xét (Nguyễn Minh Đức).* Đây là bài BĐT tam giác lượng hay và phức tạp; vẫn chưa có lời giải thuần túy lượng giác. Câu hỏi mở: liệu $k = 8$ có phải hằng số thực lớn nhất sao cho $\dfrac{3\sqrt{3}}{2\cos\frac{A}{2}\cos\frac{B}{2}\cos\frac{C}{2}} + k\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \ge 4 + \dfrac{k}{8}$ đúng với mọi tam giác $ABC$? Các bạn ở Bắc Ninh, Hà Nội, Vĩnh Phúc, Hải Dương, Bà Rịa – Vũng Tàu, Kiên Giang có lời giải tốt.

### Bài T8/357

*Cho dãy $(x_n)$ ($n = 0, 1, 2, \dots$) được xác định như sau: $x_0, x_1, x_2$ là các số dương cho trước; $x_{n+2} = \sqrt{x_{n+1}} + \sqrt{x_n} + \sqrt{x_{n-1}}$ với mọi $n \ge 1$. Chứng minh rằng dãy $(x_n)$ hội tụ và tìm giới hạn của dãy.*

**Lời giải** *(theo bạn Bùi Tiến Mạnh, 11A1, THPT Nguyễn Trãi, Hải Dương và đa số các bạn).*

Xét các dãy số $(a_n)$ và $(b_n)$ xác định bởi

$$\begin{cases} a_0 = \max\{x_0, x_1, x_2, 9\} \\ a_{n+1} = 3\sqrt{a_n}, \, n = 0, 1, 2, \dots \end{cases} \qquad \text{và} \qquad \begin{cases} b_0 = \min\{x_0, x_1, x_2, 9\} \\ b_{n+1} = 3\sqrt{b_n}, \, n = 0, 1, 2, \dots \end{cases}$$

Ta thấy dãy $(a_n)$ giảm dần về $9$, còn dãy $(b_n)$ tăng dần về $9$. Suy ra

$$\lim_{n \to +\infty} a_n = \lim_{n \to +\infty} b_n = 9 \qquad (1)$$

Ta chứng minh bằng quy nạp rằng với mọi $n \in \mathbb{N}$:

$$\begin{cases} b_n \le \min\{x_{3n}, x_{3n+1}, x_{3n+2}\} \\ a_n \ge \max\{x_{3n}, x_{3n+1}, x_{3n+2}\} \end{cases} \qquad (2)$$

Với $n = 0$ thì (2) hiển nhiên đúng. Giả sử (2) đúng với $n = k \in \mathbb{N}$. Khi đó với $n = k + 1$ ta có:

$$\begin{aligned}
b_k &\le b_{k+1} = 3\sqrt{b_k} \le x_{3k+3} = \sqrt{x_{3k+2}} + \sqrt{x_{3k+1}} + \sqrt{x_{3k}} \le 3\sqrt{a_k} = a_{k+1} \le a_k, \\
b_k &\le b_{k+1} = 3\sqrt{b_k} \le x_{3k+4} = \sqrt{x_{3k+3}} + \sqrt{x_{3k+2}} + \sqrt{x_{3k+1}} \le 3\sqrt{a_k} = a_{k+1} \le a_k, \\
b_k &\le b_{k+1} = 3\sqrt{b_k} \le x_{3k+5} = \sqrt{x_{3k+4}} + \sqrt{x_{3k+3}} + \sqrt{x_{3k+2}} \le 3\sqrt{a_k} = a_{k+1}.
\end{aligned}$$

Vậy (2) đúng với $n = k+1$, do đó đúng với mọi $n \in \mathbb{N}$. Từ (1) và (2), theo định lí kẹp ta có

$$\lim_{n \to +\infty} x_{3n} = \lim_{n \to +\infty} x_{3n+1} = \lim_{n \to +\infty} x_{3n+2} = \lim_{n \to +\infty} a_n = \lim_{n \to +\infty} b_n = 9 \implies \lim_{n \to +\infty} x_n = 9. \quad \square$$

*Nhận xét (Nguyễn Văn Mậu).* Bài toán về giới hạn dãy số ứng dụng nguyên lí kẹp khá mới lạ ở bậc phổ thông. Ngoài bạn Bùi Tiến Mạnh, các bạn ở Hà Tây, Hòa Bình, Thanh Hóa, Thừa Thiên – Huế, Bà Rịa – Vũng Tàu, Bình Định có lời giải đúng.

### Bài T9/357

*Cho tứ diện $A_1 A_2 A_3 A_4$. Mặt cầu tâm $I$, bán kính $r$ nội tiếp tứ diện tiếp xúc với các mặt đối diện các đỉnh $A_1, A_2, A_3, A_4$ theo thứ tự tại $B_1, B_2, B_3, B_4$. Gọi $h_1, h_2, h_3, h_4$ là độ dài các đường cao tương ứng hạ từ $A_1, A_2, A_3, A_4$ của tứ diện $A_1 A_2 A_3 A_4$. Chứng minh rằng với mọi điểm $M$ trong không gian, ta đều có*

$$\frac{MB_1^2}{h_1} + \frac{MB_2^2}{h_2} + \frac{MB_3^2}{h_3} + \frac{MB_4^2}{h_4} \ge r \qquad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-t9-357.svg' | relative_url }}" alt="Hình vẽ lời giải bài T9/357">
  <figcaption>Hình vẽ bài T9/357</figcaption>
</figure>

**Lời giải** *(dựa theo Vũ Việt Dũng, 12 Toán, THPT chuyên Hoàng Văn Thụ, Hòa Bình).*

Kí hiệu $V$ là thể tích tứ diện $A_1 A_2 A_3 A_4$; $S_i$ là diện tích mặt $A_j A_k A_l$ đối diện đỉnh $A_i$ ($\{i, j, k, l\} = \{1, 2, 3, 4\}$), và $\displaystyle\sum_{i=1}^4 S_i = S$ là diện tích toàn phần của tứ diện. Thế thì ta có

$$3V = S_i h_i \quad (i = 1, 2, 3, 4) \qquad (1)$$

Ngoài ra, lại vì $IB_i = r$ ($i = 1, 2, 3, 4$) nên theo định lí "con nhím", ta có đẳng thức vectơ:

$$S_1 \overrightarrow{IB_1} + S_2 \overrightarrow{IB_2} + S_3 \overrightarrow{IB_3} + S_4 \overrightarrow{IB_4} = \vec{0} \qquad (2)$$

Đặt $f = \displaystyle\sum_{i=1}^4 \frac{MB_i^2}{h_i}$. Từ (1) ta được

$$f = \frac{1}{3V}(S_1 MB_1^2 + S_2 MB_2^2 + S_3 MB_3^2 + S_4 MB_4^2) \quad (\forall M) \qquad (3)$$

trong đó

$$3V = Sr \qquad (4)$$

Mặt khác, lại có

$$MB_i^2 = \overrightarrow{MB_i}^2 = (\overrightarrow{MI} + \overrightarrow{IB_i})^2 = MI^2 + r^2 + 2\overrightarrow{MI} \cdot \overrightarrow{IB_i} \quad (i = 1, 2, 3, 4) \qquad (5)$$

Thay $MB_i^2$ từ (5) vào (3) rồi sử dụng (2) và (4) ta được

$$f = \frac{1}{3V} S(r^2 + MI^2) = r + \frac{MI^2}{r} \ge r \quad (\forall M).$$

Đẳng thức xảy ra ở $(*)$ khi và chỉ khi $MI^2 = 0$, tức là điểm $M$ trùng với tâm $I$ mặt cầu nội tiếp tứ diện $A_1 A_2 A_3 A_4$. $\square$

*Nhận xét (Nguyễn Đăng Phất).* Hầu hết các bạn dùng vectơ và định lí "con nhím", nhưng nhiều bạn quên dùng $3V = Sr$ mà phải viện đến $\sum \frac{1}{h_i} = \frac{1}{r}$. Một số bạn dùng BĐT Cauchy–Bunyakovski–Schwarz nhưng lại mặc nhiên dùng $\sum V(M A_j A_k A_l) \ge V$ mà không chứng minh. Ngoài bạn Vũ Việt Dũng, các bạn ở Hải Dương, Hải Phòng, Nghệ An, Đà Nẵng, Đăk Lăk, Tiền Giang, Bà Rịa – Vũng Tàu có lời giải gọn.

### Bài L1/357

*Trên một mặt phẳng nằm ngang có một cái nêm, góc nhọn ở đỉnh là $\alpha$. Trên mặt phẳng nghiêng của nêm có một vật gắn với lò xo có độ cứng $k$ và đầu kia của lò xo gắn chặt vào nêm (như hình vẽ). Khối lượng của nêm là $M$, khối lượng của vật là $m$. Hãy tính chu kì dao động nhỏ của toàn hệ thống, bỏ qua mọi ma sát.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-l1-357-de.svg' | relative_url }}" alt="Đề bài L1/357 — Hệ vật và lò xo trên mặt phẳng nghiêng của nêm">
  <figcaption>Hình vẽ đề bài L1/357</figcaption>
</figure>

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-l1-357-giai.svg' | relative_url }}" alt="Phân tích lực và hệ tọa độ bài L1/357">
  <figcaption>Hệ trục tọa độ và các lực tác dụng bài L1/357</figcaption>
</figure>

Các ngoại lực tác dụng lên hệ nêm và vật chỉ hướng theo phương thẳng đứng. Do đó động lượng theo phương ngang của hệ được bảo toàn, nghĩa là $M v_1 + m v_{2x} = 0$. Lấy tích phân theo thời gian, ta được $M x_1 + m x_2 = 0$.

Gọi $\Delta L$ là độ giãn của lò xo ở thời điểm $t$, ta có

$$\Delta L = \frac{x_2 - x_1}{\cos\alpha} = \frac{x_2}{\cos\alpha}\left(1 + \frac{m}{M}\right).$$

Độ dịch chuyển của vật theo phương thẳng đứng:

$$y_2 = -x_2\left(1 + \frac{m}{M}\right)\tan\alpha \implies a_{2y} = -a_{2x}\left(1 + \frac{m}{M}\right)\tan\alpha.$$

Có ba lực tác dụng lên vật là lực đàn hồi, trọng lực và phản lực. Theo định luật II Newton: $m\vec{a}_2 = \vec{F}_{\text{đh}} + m\vec{g} + \vec{N}$. Chiếu lên các trục tọa độ ta được:

$$\begin{cases} m a_{2x} = -k\Delta L \cos\alpha + N\sin\alpha \\ m a_{2y} = k\Delta L \sin\alpha - mg + N\cos\alpha \end{cases}$$

Khử $N$ và thay biểu thức của $\Delta L$ và $a_{2y}$ ta được phương trình

$$m\left(\cos^2\alpha + \left(1 + \frac{m}{M}\right)\sin^2\alpha\right) a_{2x} = -k\left(1 + \frac{m}{M}\right)x_2 + mg\tan\alpha.$$

Đây chính là phương trình mô tả dao động điều hòa của vật đối với VTCB được xác định bởi $k\Delta L_0 = mg\sin\alpha$. Đặt biến số mới $X_2 = x_2 - \dfrac{\Delta L_0}{\cos\alpha}$, phương trình trên đưa về dạng $X_2'' = -\omega^2 X_2$, trong đó

$$\omega = \sqrt{\frac{k}{m} \cdot \frac{1 + \dfrac{m}{M}}{\cos^2\alpha + \left(1 + \dfrac{m}{M}\right)\sin^2\alpha}}.$$

Chu kì dao động của hệ là

$$T = \frac{2\pi}{\omega} = 2\pi \sqrt{\frac{m}{k} \cdot \frac{\cos^2\alpha + \left(1 + \dfrac{m}{M}\right)\sin^2\alpha}{1 + \dfrac{m}{M}}}. \quad \square$$

*Nhận xét (Nguyễn Xuân Quang).* Các bạn ở Vĩnh Phúc, Bắc Ninh, Hưng Yên, Thanh Hóa, Nghệ An, Tiền Giang, Bình Phước đã gửi lời giải đúng.

### Bài L2/357

*Một mạch điện gồm một số rất lớn ô mạng, mỗi ô gồm một điện trở và hai vôn kế (như hình vẽ). Các vôn kế giống nhau, các điện trở giống nhau. Mạch điện được mắc vào nguồn điện. Cặp vôn kế đầu tiên chỉ $6\text{V}$ và $4\text{V}$. Hãy tìm:*
*a) Số chỉ của cặp vôn kế thứ hai.*
*b) Tổng số chỉ của mọi vôn kế.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-l2-357-de.svg' | relative_url }}" alt="Mạch điện vô hạn ô mạng bài L2/357">
  <figcaption>Sơ đồ mạch điện bài L2/357</figcaption>
</figure>

**Lời giải.** Gọi $R$ và $r$ tương ứng là điện trở của chiếc điện trở và của vôn kế, $X$ là điện trở tương đương của phần mạch điện còn lại (hình dưới).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/361/figures/giai-l2-357-giai.svg' | relative_url }}" alt="Mạch điện tương đương bài L2/357">
  <figcaption>Sơ đồ tương đương bài L2/357</figcaption>
</figure>

Do số ô mạng là rất lớn nên

$$\frac{rX}{r + X} + r + R = X \qquad (1)$$

Mặt khác ta có

$$I_1 = I_2 + I_X \implies \frac{6}{r} = \frac{4}{r} + \frac{4}{X} \qquad (2)$$

*(Ghi chú: từ (2) suy ra $X = 2r$; thay vào (1) được $\dfrac{2r}{3} + r + R = 2r \implies R = \dfrac{r}{3}$).*

Từ (1) và (2) suy ra $R = \dfrac{r}{3}$. Dễ dàng thấy rằng $U_R = 2\text{V}$ và

$$U_1 = U_R + U_{V_1} + U_{V_2} = 2\text{V} + 6\text{V} + 4\text{V} = 12\text{V}.$$

Kết quả cho thấy $U_1 = 12\text{V}$; $U_{V_1} = \dfrac{1}{2}U_1$; $U_{V_2} = \dfrac{1}{3}U_1$.

a) Suy ra $U_2 = U_{V_2} = 4\text{V}$; $U_{V_3} = \dfrac{1}{2}U_2 = 2\text{V}$; $U_{V_4} = \dfrac{1}{3}U_2 = \dfrac{4}{3}\text{V}$. Số chỉ của cặp vôn kế thứ hai là $2\text{V}$ và $\dfrac{4}{3}\text{V}$.

b) Tổng số chỉ của mọi vôn kế:

$$\sum U_V = (6+4) + \left(2 + \frac{4}{3}\right) + \left(\frac{2}{3} + \frac{4}{9}\right) + \dots = 10 + \frac{10}{3} + \frac{10}{3^2} + \dots + \frac{10}{3^n} + \dots = 10\left(1 + \frac{1}{3} + \frac{1}{3^2} + \dots\right) = 15\text{V}. \quad \square$$

*Nhận xét (Nguyễn Văn Thuận).* Nhiều bạn ở Thanh Hóa, Nghệ An, Hưng Yên, Vĩnh Phúc, Bà Rịa – Vũng Tàu, Hải Phòng, Hà Tĩnh, Bắc Ninh, Hà Nam có lời giải ngắn gọn và tốt.
