---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 425) & Đọc lại cho đúng"
slug: "10-giai-bai-ky-truoc-425"
section: "Giải bài kì trước"
author: "Việt Hải, Nguyễn Xuân Bình, Trần Hữu Nam, Tạ Ngọc Trí, Phạm Thị Bạch Ngọc, Hồ Quang Vinh, Nguyễn Anh Dũng, Nguyễn Thanh Hồng, Đặng Hùng Thắng, Nguyễn Minh Hà, Nguyễn Minh Đức, Nguyễn Văn Mậu, Nguyễn Xuân Quang, Nguyễn Văn Thuận"
issue: 429
month: "03"
year: 2013
magazine_pages: "18–26"
pages: "18–26"
lang: vi
permalink: /thtt/429/10-giai-bai-ky-truoc-425/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Giải bài kì trước">
</figure>

### Bài T1/425

*Tìm các số tự nhiên $N$ sao cho khi ta xóa đi vài chữ số cuối cùng của nó thì số $N$ giảm đi 1997 lần.*

**Lời giải.** Giả sử ta xóa đi $k$ chữ số cuối cùng của $N$ thì có thể viết $N = 10^k a + b$, trong đó số $b$ có $k$ chữ số. Theo giả thiết

$$10^k a + b = 1997a. \tag{1}$$

Vì $a \ge 1$ nên từ (1) có $10^k a + b \ge 1997$, suy ra $k > 2$ (2). Từ (1) có $b = a(1997 - 10^k)$ nên $10^k < 1997$, suy ra $k \le 3$. Kết hợp với (2) ta có $k = 3$. Lúc đó $b = 997a$, mà $b$ có ba chữ số nên chỉ có thể $b = 997$, $a = 1$, suy ra $N = 1997$. $\blacksquare$

*Nhận xét (Việt Hải):* Nhiều bạn ở Phú Thọ, Vĩnh Phúc, Hà Nội, Nghệ An, Hà Tĩnh, Bình Định có lời giải đúng và gọn.

### Bài T2/425

*Cho tam giác $ABC$ vuông tại $A$ có $\widehat{ACB} = 15^\circ$. Trên cạnh $AC$ lấy điểm $D$ sao cho đường thẳng qua $D$ vuông góc với $BD$ cắt cạnh $BC$ tại $E$ thỏa mãn $DE = 2DA$. Tính số đo góc $ADB$.*

**Lời giải.** Gọi $D'$ là điểm đối xứng của $D$ qua $A$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-t2.svg' | relative_url }}" alt="Hình vẽ Bài T2/425">
</figure>

- Nếu $\widehat{DBA} < 30^\circ$ thì $\widehat{DBD'} < 60^\circ$ (do tam giác $BDD'$ cân tại $B$) và $\widehat{ADB} > 60^\circ > \widehat{DBD'}$ suy ra trong $\triangle BDD'$ có $BD' > DD'$, mà $BD' = BD$, $DD' = 2AD = DE$ nên $BD > DE$ (1). Mặt khác, $\widehat{C} = 15^\circ \Rightarrow \widehat{ABC} = 75^\circ$, mà $\widehat{ABD} < 30^\circ$ nên $\widehat{DBE} > 45^\circ \Rightarrow \widehat{BED} < 45^\circ \Rightarrow BD < DE$, điều này mâu thuẫn với (1).
- Lập luận tương tự ta thấy không thể xảy ra trường hợp $\widehat{DBA} > 30^\circ$.

Vậy phải có $\widehat{DBA} = 30^\circ$, suy ra $\widehat{ADB} = 60^\circ$. $\blacksquare$

*Nhận xét (Nguyễn Xuân Bình):* Tuyên dương các bạn có đáp số đúng ở Phú Thọ (THCS Lâm Thao) và Hải Phòng (THCS Hồng Bàng).

### Bài T3/425

*Tìm số nguyên dương $n$ để $[A] = 4951$ với $A$ là tổng của $n$ số hạng sau:*

$$A = \left(1 + \frac{1}{2}\right) + \left(2 + \frac{2}{2^2}\right) + \left(3 + \frac{3}{2^3}\right) + \dots + \left(n + \frac{n}{2^n}\right)$$

*trong đó kí hiệu $[x]$ là số nguyên lớn nhất không vượt quá $x$.*

**Lời giải.** Ta có

$$A = (1 + 2 + \dots + n) + \left(\frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \dots + \frac{n}{2^n}\right) = \frac{n(n+1)}{2} + B$$

với $B = \dfrac{1}{2} + \dfrac{2}{2^2} + \dfrac{3}{2^3} + \dots + \dfrac{n}{2^n}$. Rõ ràng $B \ge \dfrac{1}{2} + \dfrac{2}{2^2} = 1$, $\forall n \in \mathbb{N}^*$ (với $n \ge 2$). Ta cũng có

$$B = 2B - B = \left(1 + \frac{2}{2} + \frac{3}{2^2} + \dots + \frac{n}{2^{n-1}}\right) - \left(\frac{1}{2} + \frac{2}{2^2} + \frac{3}{2^3} + \dots + \frac{n}{2^n}\right) = 1 + \frac{1}{2} + \frac{1}{2^2} + \dots + \frac{1}{2^{n-1}} - \frac{n}{2^n}.$$

Đặt $C = 1 + \dfrac{1}{2} + \dfrac{1}{2^2} + \dots + \dfrac{1}{2^{n-1}}$, suy ra $2C = 2 + 1 + \dfrac{1}{2} + \dots + \dfrac{1}{2^{n-2}}$. Do đó $C = 2C - C = 2 - \dfrac{1}{2^{n-1}}$.

Vậy $B = 2 - \dfrac{1}{2^{n-1}} - \dfrac{n}{2^n} = 2 - \dfrac{2 + n}{2^n} < 2$.

Do đó $1 \le B < 2 \Rightarrow [B] = 1$. Vì với $\forall n \in \mathbb{N}^*$ thì $\dfrac{n(n+1)}{2} \in \mathbb{N}^*$, nên $[A] = \dfrac{n(n+1)}{2} + [B]$

$$\Leftrightarrow 4951 = \frac{n(n+1)}{2} + 1 \Leftrightarrow n(n+1) = 9900 \Leftrightarrow (n - 99)(n + 100) = 0 \Leftrightarrow n = 99\ (\text{do } n \in \mathbb{N}^*).$$

Vậy $n = 99$ là giá trị cần tìm. $\blacksquare$

*Nhận xét (Trần Hữu Nam):* Đây là bài toán hay về phần nguyên; tuyên dương nhiều bạn ở Vĩnh Phúc, Phú Thọ, Bắc Ninh, Hà Nội, Hà Nam, Thanh Hóa, Nghệ An, Hà Tĩnh, Quảng Ngãi.

### Bài T4/425

*Tìm giá trị nhỏ nhất của biểu thức $P = \dfrac{1 + \sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}}{xy + yz + zx}$, trong đó $x, y, z$ là ba số thực dương thỏa mãn điều kiện $x + y + z = 3$.*

**Lời giải.** Từ điều kiện $x + y + z = 3$ suy ra

$$2(x^2 + y^2 + z^2) + 4(xy + yz + zx) = 18. \tag{1}$$

Mặt khác, áp dụng bất đẳng thức Cauchy cho các số dương ta có

$$2x^2 + 3\sqrt[3]{x} = x^2 + x^2 + \sqrt[3]{x} + \sqrt[3]{x} + \sqrt[3]{x} \ge 5x.$$

Đẳng thức xảy ra khi $x = 1$. Tương tự ta cũng có $2y^2 + 3\sqrt[3]{y} \ge 5y$, $2z^2 + 3\sqrt[3]{z} \ge 5z$. Cộng theo vế các bất đẳng thức trên được

$$2(x^2 + y^2 + z^2) + 3(\sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}) \ge 5(x + y + z) \Leftrightarrow 2(x^2 + y^2 + z^2) + 3(1 + \sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}) \ge 18. \tag{2}$$

Từ (1) và (2) suy ra $3(1 + \sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}) \ge 4(xy + yz + zx)$. Do đó ta có $P = \dfrac{1 + \sqrt[3]{x} + \sqrt[3]{y} + \sqrt[3]{z}}{xy + yz + zx} \ge \dfrac{4}{3}$. Đẳng thức xảy ra khi $x = y = z = 1$. Vậy giá trị nhỏ nhất của biểu thức $P$ bằng $\dfrac{4}{3}$ đạt được khi $x = y = z = 1$. $\blacksquare$

*Nhận xét (Tạ Ngọc Trí):* Tuyên dương các bạn có lời giải tốt ở Phú Thọ, Vĩnh Phúc, Thanh Hóa, Nghệ An.

### Bài T5/425

*Giải phương trình $x^2 - 2x + 7 + \sqrt{x + 3} = 2\sqrt{1 + 8x} + \sqrt{1 + \sqrt{1 + 8x}}$.*

**Lời giải.** Biến đổi phương trình đã cho thành

$$\begin{aligned}
x^2 + 6x + 9 + \sqrt{x + 3} &= 1 + 1 + 8x + 2\sqrt{1 + 8x} + \sqrt{1 + \sqrt{1 + 8x}} \\
\Leftrightarrow (x + 3)^2 + \sqrt{x + 3} &= (1 + \sqrt{1 + 8x})^2 + \sqrt{1 + \sqrt{1 + 8x}}. \tag{1}
\end{aligned}$$

Đặt $\sqrt{x + 3} = a$, $\sqrt{1 + \sqrt{1 + 8x}} = b$ (với $a > 0, b > 0$). Khi đó PT (1) trở thành

$$a^4 + a = b^4 + b \Leftrightarrow a^4 - b^4 + a - b = 0 \Leftrightarrow (a - b)\left((a + b)(a^2 + b^2) + 1\right) = 0.$$

Vì $a > 0, b > 0$ nên $(a + b)(a^2 + b^2) + 1 > 0$. Do đó $a - b = 0 \Leftrightarrow a = b$. Tức là

$$\sqrt{x + 3} = \sqrt{1 + \sqrt{1 + 8x}} \Leftrightarrow x + 3 = 1 + \sqrt{1 + 8x} \Leftrightarrow x + 2 = \sqrt{1 + 8x}$$

$$\Leftrightarrow \begin{cases} x + 2 \ge 0 \\ 1 + 8x = (x + 2)^2 \end{cases} \Leftrightarrow \begin{cases} x \ge -2 \\ x^2 - 4x + 3 = 0 \end{cases} \Leftrightarrow \left[\begin{array}{l} x = 1 \\ x = 3. \end{array}\right.$$

Vậy tập nghiệm của phương trình là $\{1; 3\}$. $\blacksquare$

*Nhận xét (Phạm Thị Bạch Ngọc):* Tuyên dương các bạn đặt ẩn phụ gọn gàng ở Phú Thọ, Hà Nam, Vĩnh Phúc, Nghệ An, Hà Tĩnh, Quảng Ngãi, TP. Hồ Chí Minh, Vĩnh Long.

### Bài T6/425

*Cho tam giác $ABC$ không cân. Kẻ các đường trung tuyến $AA', BB', CC'$; các đường cao $AH, BF$ và $CK$. Biết rằng $CK = BB'$, $BF = AA'$. Tìm tỉ số $\dfrac{CC'}{AH}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-t6.svg' | relative_url }}" alt="Hình vẽ Bài T6/425">
</figure>

Không mất tính tổng quát giả sử rằng $1 = AB < AC < BC$. Gọi $M$ là trọng tâm tam giác $ABC$; kẻ $A'E \perp AC$, $B'Q \perp AB$. Khi đó $A'E = \dfrac{1}{2}BF = \dfrac{1}{2}AA'$, suy ra $\widehat{A'AE} = 30^\circ$. Tương tự $\widehat{B'BA} = 30^\circ$. Để ý rằng $\widehat{A'B'M} = \widehat{B'BA} = \widehat{B'AM} = 30^\circ$, ta thấy $\triangle B'A'M \backsim \triangle AA'B'$, dẫn đến

$$\frac{A'B'}{A'M} = \frac{AA'}{A'B'} \Rightarrow A'B'^2 = AA' \cdot A'M$$

hay $A'B'^2 = 3A'M^2$. Từ đó suy ra $\widehat{A'MB'} = 120^\circ$ hoặc $\widehat{A'MB'} = 60^\circ$ (theo định lí sin cho tam giác $A'MB'$).

- Nếu $\widehat{A'MB'} = 120^\circ$ thì tam giác $A'MB'$ cân tại $M$, tam giác $AMB$ cân tại $M$, suy ra $AA' = BB'$, nên $AC = BC$, mâu thuẫn với giả thiết $AC < BC$. Khả năng này không xảy ra.
- Trong trường hợp $\widehat{A'MB'} = 60^\circ$, ta có $\widehat{B'A'A} = \widehat{A'AB} = 90^\circ$, $\widehat{B'BA} = 30^\circ$, tam giác $BAB'$ cân tại $A$, nên $AB' = AB = 1$. Từ đó tìm được $AC = 2AB = 2$; $\widehat{BAC} = 120^\circ$. Áp dụng định lí côsin cho tam giác $ACC'$ ta có

$$CC'^2 = AC^2 + AC'^2 - 2AC \cdot AC' \cdot \cos 120^\circ = \frac{21}{4} \Rightarrow CC' = \frac{\sqrt{21}}{2}.$$

Xét tam giác vuông $AA'B'$ có $AA'^2 = AB'^2 - A'B'^2 = \dfrac{3}{4}$. Mặt khác

$$AH = \frac{AA' \cdot AB}{\sqrt{AA'^2 + AB^2}} = \frac{\sqrt{21}}{7}. \quad \text{Do đó } \frac{CC'}{AH} = \frac{7}{2}. \quad \blacksquare$$

*Nhận xét (Hồ Quang Vinh):* Tuyên dương các bạn có lời giải gọn ở Hà Nội, Vĩnh Phúc, Hòa Bình, Hải Phòng, Hưng Yên, Thái Bình, Thanh Hóa, Nghệ An, Quảng Ngãi, Phú Yên.

### Bài T7/425

*Cho $a_1, a_2, \dots, a_n$ ($n \ge 3$) là các số thực dương thỏa mãn điều kiện*

$$(a_1 + a_2 + \dots + a_n)^2 > \frac{3n - 1}{3}(a_1^2 + a_2^2 + \dots + a_n^2).$$

*Chứng minh rằng khi đó $a_i, a_j, a_k$ là độ dài ba cạnh của một tam giác, trong đó $i, j, k$ là các số tự nhiên thỏa mãn điều kiện $0 < i < j < k \le n$.*

**Lời giải.** Giả sử có ba số nào đó không là độ dài ba cạnh của một tam giác, chẳng hạn là $a_1, a_2, a_3$ và $a_1 + a_2 < a_3$ (1). Áp dụng bất đẳng thức Bunyakovsky cho hai dãy, mỗi dãy có $n - 2$ số thực: dãy thứ nhất $\sqrt{a_1^2 + a_2^2 + a_3^2}, a_4, a_5, \dots, a_n$; dãy thứ hai $\sqrt{\dfrac{8}{3}}$ và $n - 3$ số $1$. Ta có

$$\left(\sqrt{\frac{8}{3}(a_1^2 + a_2^2 + a_3^2)} + a_4 + a_5 + \dots + a_n\right)^2 \le \left(\frac{8}{3} + n - 3\right)(a_1^2 + a_2^2 + \dots + a_n^2)$$

hay $\dfrac{3n - 1}{3}(a_1^2 + a_2^2 + \dots + a_n^2) \ge \left(\sqrt{\dfrac{8}{3}(a_1^2 + a_2^2 + a_3^2)} + a_4 + a_5 + \dots + a_n\right)^2$. Kết hợp với BĐT điều kiện suy ra

$$(a_1 + a_2 + \dots + a_n)^2 > \left(\sqrt{\frac{8}{3}(a_1^2 + a_2^2 + a_3^2)} + a_4 + a_5 + \dots + a_n\right)^2$$

$$\Rightarrow a_1 + a_2 + a_3 > \sqrt{\frac{8}{3}(a_1^2 + a_2^2 + a_3^2)} \Rightarrow 3(a_1 + a_2 + a_3)^2 > 8(a_1^2 + a_2^2 + a_3^2)$$

$$\Rightarrow 5(a_1^2 + a_2^2 + a_3^2) < 6(a_1a_2 + a_2a_3 + a_3a_1). \tag{2}$$

Giả sử $a_3 = a_1 + a_2 + x$ với $x \ge 0$. Thay vào (2), ta được

$$5\left(a_1^2 + a_2^2 + (a_1 + a_2 + x)^2\right) < 6\left(a_1a_2 + (a_1 + a_2)(a_1 + a_2 + x)\right).$$

Rút gọn thành

$$4(a_1^2 + a_2^2) - 8a_1a_2 + 5x^2 + 4x(a_1 + a_2) < 0 \Leftrightarrow 4(a_1 - a_2)^2 + 5x^2 + 4x(a_1 + a_2) < 0.$$

Bất đẳng thức không xảy ra (do biểu thức ở vế trái không âm). Giả thiết (1) sai. Vậy $a_i, a_j, a_k$ là độ dài ba cạnh của một tam giác với $0 < i < j < k \le n$. $\blacksquare$

*Nhận xét (Nguyễn Anh Dũng):* Bạn Nguyễn Trung Hiếu (Hưng Yên) đặt câu hỏi mở rộng: có thể thay $\dfrac{1}{3}$ bởi $c > \dfrac{1}{3}$ trong $\left(n - \dfrac{1}{3}\right)$ hay không? Tuyên dương các bạn có lời giải tốt ở Nam Định, Thái Bình, Hà Tĩnh, Hưng Yên, Nghệ An, Vĩnh Phúc, Hà Nam.

### Bài T8/425

*Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình bình hành có thể tích là $V$. Mặt phẳng $(P)$ cắt các cạnh $SA, SB, SC, SD$ lần lượt tại $A', B', C', D'$ thỏa mãn đẳng thức $\dfrac{SA}{SA'} + \dfrac{SB}{SB'} + \dfrac{SC}{SC'} + \dfrac{SD}{SD'} = 8$. Đặt thể tích của hình chóp $S.A'B'C'$ là $V_1$ và thể tích của hình chóp $S.A'C'D'$ là $V_2$. Chứng minh rằng*

$$\frac{1}{\sqrt[3]{V_1}} + \frac{1}{\sqrt[3]{V_2}} \le \frac{4\sqrt[3]{2}}{\sqrt[3]{V}}.$$

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-t8.svg' | relative_url }}" alt="Hình vẽ Bài T8/425">
</figure>

Gọi $O$ là tâm hình bình hành $ABCD$, và $O'$ là giao điểm của $SO$ với $(P)$. Xét tam giác $SAC$ có $SO$ là trung tuyến. Kẻ $AI, CK$ song song với $SO$ ($I, K$ thuộc đường thẳng $A'C'$). Khi đó $OO'$ là đường trung bình của hình thang $ACKI$, ta có

$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{IA + SO'}{SO'} + \frac{CK + SO'}{SO'} = \frac{2SO}{SO'}. \tag{1}$$

Tương tự, xét tam giác $SBD$, ta cũng có

$$\frac{SB}{SB'} + \frac{SD}{SD'} = \frac{2SO}{SO'}. \tag{2}$$

Từ (1), (2), kết hợp với giả thiết suy ra $\dfrac{SO}{SO'} = 2$. Áp dụng BĐT Cauchy cho ba số dương ta có

$$\sqrt[3]{\frac{V}{2V_1}} = \sqrt[3]{\frac{V_{S.ABC}}{V_1}} = \sqrt[3]{\frac{SA}{SA'} \cdot \frac{SB}{SB'} \cdot \frac{SC}{SC'}} \le \frac{1}{3}\left(\frac{SA}{SA'} + \frac{SB}{SB'} + \frac{SC}{SC'}\right). \tag{3}$$

Tương tự ta có

$$\sqrt[3]{\frac{V}{2V_2}} \le \frac{1}{3}\left(\frac{SA}{SA'} + \frac{SC}{SC'} + \frac{SD}{SD'}\right). \tag{4}$$

Từ (3), (4) ta có

$$\sqrt[3]{\frac{V}{2V_1}} + \sqrt[3]{\frac{V}{2V_2}} \le \frac{1}{3}\left(8 + \frac{SA}{SA'} + \frac{SC}{SC'}\right) = 4.$$

Do đó $\dfrac{1}{\sqrt[3]{V_1}} + \dfrac{1}{\sqrt[3]{V_2}} \le \dfrac{4\sqrt[3]{2}}{\sqrt[3]{V}}$. Đẳng thức xảy ra khi và chỉ khi $(P)$ đi qua trung điểm của $SO$ và song song với mặt phẳng $(ABCD)$. $\blacksquare$

*Nhận xét (Nguyễn Thanh Hồng):* Tuyên dương các bạn có lời giải tốt ở Thái Bình, Phú Yên, Đồng Tháp, Hà Nội, Đồng Nai, Hải Dương, Đăk Lăk, Hà Tĩnh, Nghệ An.

### Bài T9/425

*Viết $2012^{2013}$ thành tổng của 2013 số nguyên dương $a_1, a_2, a_3, \dots, a_{2013}$. Đặt $T = a_1^{13} + a_2^{13} + a_3^{13} + \dots + a_{2013}^{13}$. Chứng minh rằng $T + 2012^{2013}$ không là số chính phương.*

**Lời giải.** *(Theo bạn Trần Hồng Quân, 10T1, THPT chuyên Hà Tĩnh)*

Theo Định lí nhỏ Fermat ta có $a_i^{13} \equiv a_i \pmod{13}$ ($i = 1, 2, \dots, 2013$). Do đó

$$T = \sum_{i=1}^{2013} a_i^{13} \equiv \sum_{i=1}^{2013} a_i = 2012^{2013} \pmod{13}.$$

Vậy $T + 2012^{2013} \equiv 2 \cdot 2012^{2013} \pmod{13}$. Suy ra $2012^3 \equiv 1000 \equiv -1 \pmod{13}$ (vì $2012 \equiv 10 \pmod{13}$), nên

$$2012^{2013} = (2012^3)^{671} \equiv -1 \pmod{13}, \qquad 2 \cdot 2012^{2013} \equiv -2 \equiv 11 \pmod{13}.$$

Vậy $T + 2012^{2013} \equiv 11 \pmod{13}$. Vì một số chính phương khi chia cho 13 chỉ có dư là $0, 1, 3, 4, 9, 10, 12$, nên $T + 2012^{2013}$ không thể là số chính phương. $\blacksquare$

*Nhận xét (Đặng Hùng Thắng):* Tuyên dương các bạn có lời giải tốt ở Quảng Bình, Phú Thọ, Vĩnh Phúc, Quảng Ngãi, Hưng Yên, Thái Bình, Đăk Lăk.

### Bài T10/425

*Cho tam giác $ABC$. Đường tròn $(I)$ nội tiếp tam giác tiếp xúc các cạnh $BC, CA, AB$ theo thứ tự tại $D, E, F$. Gọi $M$ là giao điểm của $BC$ với đường phân giác trong góc $BIC$, $N$ là giao điểm của $EF$ với đường phân giác trong góc $EDF$. Chứng minh rằng ba điểm $A, M, N$ thẳng hàng.*

**Lời giải.** Bỏ qua trường hợp đơn giản $AB = AC$. Không mất tính tổng quát giả sử $AB > AC$. Gọi $P, Q$ theo thứ tự là giao điểm của $AI$ với $(I)$ và $EF$ (hình vẽ).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-t10.svg' | relative_url }}" alt="Hình vẽ Bài T10/425">
</figure>

Dễ thấy ba điểm $D, N, P$ thẳng hàng (1). Ta thấy

$$\widehat{IMC} = \widehat{MIB} + \widehat{MBI} = \frac{1}{2}\widehat{BIC} + \widehat{MBI} = \frac{1}{2}(180^\circ - \widehat{IBC} - \widehat{ICB}) + \widehat{MBI} = 90^\circ + \frac{\widehat{ABC}}{4} - \frac{\widehat{ACB}}{4};$$

$$\widehat{NDC} = \widehat{NDE} + \widehat{EDC} = \frac{1}{2}\widehat{FDE} + \widehat{EDC} = \frac{1}{2}(180^\circ - \widehat{FDB} - \widehat{EDC}) + \widehat{EDC} = 90^\circ + \frac{\widehat{IBD}}{2} - \frac{\widehat{ICD}}{2} = 90^\circ + \frac{\widehat{ABC}}{4} - \frac{\widehat{ACB}}{4}.$$

Vậy $\widehat{IMC} = \widehat{NDC}$. Do đó $IM \parallel ND$ (2). Từ (1) và (2) suy ra $IM \parallel PN$ (3).

Từ (3), chú ý rằng $ID = IP$, suy ra $\widehat{MID} = \widehat{IDP} = \widehat{QPN}$. Kết hợp với $BC$ tiếp xúc với $(I)$, $P$ là trung điểm của cung $\widehat{EF}$, ta có

$$\widehat{IDM} = \widehat{PDM} - \widehat{IDP} = \frac{1}{2}\text{sđ}\widehat{PED} - \widehat{IDP} = \frac{1}{2}\text{sđ}\widehat{PE} + \frac{1}{2}\text{sđ}\widehat{ED} - \widehat{IDP} = \frac{1}{2}\text{sđ}\widehat{PF} + \frac{1}{2}\text{sđ}\widehat{ED} - \widehat{IDP} = \widehat{PNF} - \widehat{QPN} = \widehat{PQN}.$$

Vậy các tam giác $IDM, PQN$ đồng dạng. Do đó $\dfrac{IM}{PN} = \dfrac{DI}{QP}$. Kết hợp với $DI = IP$, ta có $\dfrac{IM}{PN} = \dfrac{IP}{QP}$. Mặt khác, vì $\widehat{IEA} = 90^\circ$, $EQ \perp IP$, $IE = IP$ nên $IQ \cdot IA = IE^2 = IP^2$. Do đó

$$\frac{QP}{IP} = 1 - \frac{IQ}{IP} = 1 - \frac{IP}{IA} = \frac{PA}{IA}. \quad \text{Suy ra } \frac{IP}{QP} = \frac{IA}{PA}.$$

Vậy $\dfrac{IM}{PN} = \dfrac{IA}{PA}$ (4). Từ (3) và (4), theo định lí Thales, suy ra $A, M, N$ thẳng hàng. $\blacksquare$

*Nhận xét (Nguyễn Minh Hà):* Tuyên dương các bạn có lời giải tốt ở Hà Tĩnh, TP. Hồ Chí Minh, Thanh Hóa, Hưng Yên, Thái Bình, Phú Yên, Nam Định, Hà Nội.

### Bài T11/425

*Với hai đa thức có hệ số nguyên $p(x)$ và $q(x)$, ta viết $p(x) \equiv q(x) \pmod{2}$ nếu $p(x) - q(x)$ là một đa thức có tất cả các hệ số đều chia hết cho 2. Cho dãy đa thức $p_n(x)$ thỏa mãn $p_1(x) = p_2(x) = 1$ và $p_{n+2}(x) = p_{n+1}(x) + x \cdot p_n(x)$, $\forall n \in \mathbb{N}^*$. Chứng minh rằng $p_{2^n}(x) \equiv 1 \pmod{2}$, $\forall n \in \mathbb{N}$.*

**Lời giải.** Để cho gọn ta quy ước viết $p_n(x)$ là $p_n$, $n = 1, 2, 3, \dots$ Từ giả thiết ta có

$$\begin{aligned}
p_{n+4} &= p_{n+3} + xp_{n+2} = (p_{n+2} + xp_{n+1}) + xp_{n+2} \\
&= (x + 1)p_{n+2} + xp_{n+1} = (x + 1)p_{n+2} + x(p_{n+2} - xp_n) \\
&= (2x + 1)p_{n+2} - x^2 p_n \\
&\equiv p_{n+2} + x^2 p_n \pmod{2}, \quad \forall n = 1, 2, 3, \dots \tag{1}
\end{aligned}$$

Tiếp theo, ta sẽ chứng minh bằng quy nạp theo $n \in \mathbb{N}^*$ rằng

$$p_{2n} \equiv p_n^2 \pmod{2}. \tag{2}$$

Thật vậy với $n = 1$, $p_2 = p_1 = 1$, khẳng định (2) đúng. Giả sử khẳng định (2) đã đúng với $n = 1, 2, 3, \dots, k$, ta chứng minh (2) cũng đúng với $n = k + 1$. Thật vậy từ (1) ta suy ra

$$p_{2k+2} \equiv p_{2k} + x^2 p_{2k-2} \equiv p_k^2 + x^2 p_{k-1}^2 \equiv (p_k + xp_{k-1})^2 = p_{k+1}^2 \pmod{2}.$$

Như vậy khẳng định (2) đúng. Áp dụng ta có với mọi $n \in \mathbb{N}^*$ thì

$$p_{2^n} \equiv p_{2^{n-1}}^2 \equiv p_{2^{n-2}}^4 \equiv \dots \equiv p_1^{2^n} \equiv 1 \pmod{2}.$$

Khẳng định của bài toán đã được chứng minh. $\blacksquare$

*Nhận xét (Nguyễn Minh Đức):* Bài toán số học – đa thức hay; tuyên dương các bạn có lời giải đúng ở Hòa Bình, Hưng Yên, Vĩnh Phúc, Thái Bình, Nghệ An, Hà Tĩnh, Phú Yên.

### Bài T12/425

*Giả sử $ABC$ là một tam giác nhọn. Chứng minh rằng*

$$\frac{\cos B\cos C}{\cos\dfrac{B - C}{2}} + \frac{\cos C\cos A}{\cos\dfrac{C - A}{2}} + \frac{\cos A\cos B}{\cos\dfrac{A - B}{2}} \le \frac{3}{4}.$$

**Lời giải.** *(Theo đa số các bạn)*

Vì tam giác $ABC$ là một tam giác nhọn nên $\cos A > 0, \cos B > 0, \cos C > 0$. Áp dụng bất đẳng thức giữa trung bình cộng và trung bình nhân (AM–GM), ta được

$$\frac{2\cos B\cos C}{\cos\dfrac{B - C}{2}} = \frac{4\cos B\cos C}{\cos B + \cos C}\sin\frac{A}{2} \le 2\sqrt{\cos B\cos C}\sin\frac{A}{2} \le \cos B\cos C + \sin^2\frac{A}{2}.$$

Tương tự ta có

$$\frac{2\cos C\cos A}{\cos\dfrac{C - A}{2}} \le \cos C\cos A + \sin^2\frac{B}{2}; \qquad \frac{2\cos A\cos B}{\cos\dfrac{A - B}{2}} \le \cos A\cos B + \sin^2\frac{C}{2}.$$

Cộng các BĐT trên theo từng vế, ta thu được

$$2\left(\frac{\cos B\cos C}{\cos\dfrac{B - C}{2}} + \frac{\cos C\cos A}{\cos\dfrac{C - A}{2}} + \frac{\cos A\cos B}{\cos\dfrac{A - B}{2}}\right) \le \cos A\cos B + \cos B\cos C + \cos C\cos A + \sin^2\frac{A}{2} + \sin^2\frac{B}{2} + \sin^2\frac{C}{2}. \tag{*}$$

Sử dụng các kết quả $\cos A + \cos B + \cos C \le \dfrac{3}{2}$, $\sin^2\dfrac{A}{2} + \sin^2\dfrac{B}{2} + \sin^2\dfrac{C}{2} = \dfrac{1}{2}(3 - (\cos A + \cos B + \cos C))$ và $\cos A\cos B + \cos B\cos C + \cos C\cos A \le \dfrac{1}{3}(\cos A + \cos B + \cos C)^2$, từ $(*)$ ta thu được

$$2\left(\frac{\cos B\cos C}{\cos\dfrac{B - C}{2}} + \frac{\cos C\cos A}{\cos\dfrac{C - A}{2}} + \frac{\cos A\cos B}{\cos\dfrac{A - B}{2}}\right) \le \frac{1}{3} \cdot \frac{3}{2}(\cos A + \cos B + \cos C) + \frac{1}{2}\left(3 - (\cos A + \cos B + \cos C)\right) = \frac{3}{2}.$$

Do đó

$$\frac{\cos B\cos C}{\cos\dfrac{B - C}{2}} + \frac{\cos C\cos A}{\cos\dfrac{C - A}{2}} + \frac{\cos A\cos B}{\cos\dfrac{A - B}{2}} \le \frac{3}{4}.$$

Đẳng thức xảy ra khi tam giác $ABC$ đều. $\blacksquare$

*Nhận xét (Nguyễn Văn Mậu):* Tuyên dương các bạn có lời giải tốt ở Hà Nội, Hưng Yên, Nam Định, Hà Tĩnh, Nghệ An, Bình Định, Long An, Cà Mau, Đăk Lăk.

### Bài L1/425

*Một khung dây dẫn điện gồm các cạnh của một hình lập phương, mỗi cạnh có điện trở là $R = 12\,\Omega$. Gọi các điểm $J, M, K, L, N$ lần lượt là trung điểm của các cạnh $AF, AB, GB, HD, BD$ (hình vẽ). Hãy tính điện trở của khung dây khi cho dòng điện vào và ra ở hai điểm sau: a) $A$ và $H$; b) $A$ và $D$; c) $A$ và $B$; d) $J$ và $L$; e) $J$ và $K$; f) $M$ và $N$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-l1-cube.svg' | relative_url }}" alt="Khung dây hình lập phương Bài L1/425">
</figure>

**Lời giải.**

a) Khi dòng điện vào $A$ ra $H$. Chập các điểm có cùng điện thế: $B \equiv E \equiv F$; $D \equiv I \equiv G$ rồi vẽ lại mạch như hình vẽ. Dùng công thức tính điện trở của đoạn mạch song song và nối tiếp ta tính được $R_{AH} = 10\,\Omega$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/429/figures/fig-10-l1-circuit.svg' | relative_url }}" alt="Sơ đồ mạch tương đương câu a Bài L1/425">
</figure>

b) Khi dòng điện vào $A$ ra $D$. Chập các điểm $B \equiv E \equiv I \equiv G$, bỏ qua được các điện trở $IE$ và $BG$, vẽ lại mạch ta sẽ tính được $R_{AD} = 9\,\Omega$.

c) Khi dòng điện vào $A$ ra $B$. Chập các điểm $E$ và $F$; $G$ và $D$. Vẽ lại mạch ta sẽ tính được $R_{AB} = 7\,\Omega$.

d) Khi dòng điện vào $J$ ra $L$. Chập các điểm $A$ và $F$; $H$ và $D$; $I, G, E$ và $B$. Bỏ qua hai điện trở $IE$ và $GB$. Vẽ lại mạch ta tính được $R_{JL} = 12\,\Omega$.

e) Khi dòng điện vào $J$ ra $K$. Chập các điểm: $F$ và $A$; $I$ và $E$; $H$ và $D$; $G$ và $B$. Bỏ qua hai điện trở $IE$ và $HD$ ta sẽ tính được $R_{JK} = 10{,}5\,\Omega$.

f) Khi dòng điện vào $M$ và ra $N$. Chập các điểm $B, E, I$, và $G$. Bỏ qua các điện trở $IE$ và $GB$, ta sẽ tính được $R_{MN} = 8{,}25\,\Omega$.

*Nhận xét (Nguyễn Xuân Quang):* Tuyên dương các bạn có lời giải đúng ở Thanh Hóa, Nghệ An, Đồng Tháp, Tiền Giang.

### Bài L2/425

*Trên một sợi dây đàn hồi $CB$ có sóng dừng, đầu $B$ cố định. Xét dao động của một phần tử tại điểm $M$ trên dây cách đầu cố định $B$ một khoảng $MB = d$. Giả sử tại thời điểm $t$, sóng tới truyền đến $B$ có phương trình $u_B = A\cos 2\pi ft$. Viết phương trình dao động của phần tử tại $M$ khi có sóng tới và sóng phản xạ liên tục đi qua đó. Từ phương trình này nêu lên:*

*a) Công thức xác định vị trí của bụng sóng và nút sóng theo khoảng cách $d$.*

*b) Nhận xét về pha dao động của các phần tử trên dây.*

**Lời giải.** Phương trình dao động tại $M$ do sóng tới từ $C$ truyền đến là

$$u_{1M} = A\cos\left(2\pi ft + \frac{2\pi d}{\lambda}\right).$$

Sóng phản xạ tại $B$ có phương trình $u'_B = -A\cos(2\pi ft) = A\cos(2\pi ft - \pi)$. Phương trình dao động tại $M$ do sóng phản xạ từ $B$ truyền đến là

$$u_{2M} = A\cos\left(2\pi ft - \frac{2\pi d}{\lambda} - \pi\right).$$

Dao động tại $M$ là tổng hợp hai dao động do sóng tới và sóng phản xạ truyền đến:

$$u_M = u_{1M} + u_{2M} = 2A\cos\left(\frac{2\pi d}{\lambda} + \frac{\pi}{2}\right)\cos\left(2\pi ft - \frac{\pi}{2}\right). \tag{1}$$

a) Từ (1) suy ra vị trí bụng sóng thỏa mãn điều kiện

$$\cos\left(\frac{2\pi d}{\lambda} + \frac{\pi}{2}\right) = \pm 1 \Rightarrow d = \left(k + \frac{1}{2}\right)\frac{\lambda}{2}, \quad k = 0, 1, 2, \dots$$

Vị trí nút sóng thỏa mãn điều kiện

$$\cos\left(\frac{2\pi d}{\lambda} + \frac{\pi}{2}\right) = 0 \Rightarrow d = \frac{k\lambda}{2}, \quad k = 0, 1, 2, \dots$$

b) Từ (1) ta thấy:

- Các điểm thỏa mãn điều kiện $-1 \le \cos\left(\dfrac{2\pi d}{\lambda} + \dfrac{\pi}{2}\right) < 0$ hay $k\lambda < d \le \left(k + \dfrac{1}{2}\right)\lambda$ ($k = 0, 1, 2, \dots$) dao động cùng pha (2).
- Các điểm thỏa mãn điều kiện $0 < \cos\left(\dfrac{2\pi d}{\lambda} + \dfrac{\pi}{2}\right) \le 1$ hay $\left(k + \dfrac{1}{2}\right)\lambda \le d < (k + 1)\lambda$ ($k = 0, 1, 2, \dots$) cũng dao động cùng pha, nhưng các điểm này dao động ngược pha với các điểm thỏa mãn (2).

*Nhận xét (Nguyễn Văn Thuận):* Tuyên dương các bạn có lời giải tốt ở Nghệ An, Thanh Hóa, Thái Nguyên.

## Đọc lại cho đúng

Trên Tạp chí TH&amp;TT số 428, tháng 2 năm 2013 xin được đọc lại câu b) đề bài **T11/428** như sau:

$$\text{b) } OD \cdot OE \cdot OF \le \frac{1}{27} AB \cdot BC \cdot CA.$$

Thành thật xin lỗi bạn đọc. — *TH&amp;TT*
