---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 419)"
slug: "11-giai-bai-ky-truoc-419"
section: "Giải bài kì trước"
author: "Ban Biên tập THTT"
issue: 423
month: "09"
year: 2012
magazine_pages: "18–27"
pages: "18–27"
lang: vi
permalink: /thtt/423/11-giai-bai-ky-truoc-419/
---

### Bài T1/419

*Cho $A = \dfrac{1}{1^2} + \dfrac{1}{2^2} + \dfrac{1}{3^2} + \dots + \dfrac{1}{50^2}$ (50 số hạng) và $B = \dfrac{165}{101}$. So sánh $A$ và $B$.*

**Lời giải.** Với mỗi số nguyên dương $n$, ta có

$$\frac{1}{n^2} = \frac{4}{4n^2} < \frac{4}{4n^2 - 1} = \frac{4}{(2n-1)(2n+1)} = 2\left(\frac{1}{2n-1} - \frac{1}{2n+1}\right).$$

Cho $n = 3, 4, \dots, 50$ và cộng vế theo vế, đặt $C = \sum_{n=3}^{50} \dfrac{1}{n^2}$:

$$C < 2\left(\frac{1}{5} - \frac{1}{7} + \frac{1}{7} - \frac{1}{9} + \dots + \frac{1}{99} - \frac{1}{101}\right) = 2\left(\frac{1}{5} - \frac{1}{101}\right).$$

Suy ra

$$A - 1 = \frac{1}{4} + C < \frac{1}{4} + \frac{2}{5} - \frac{2}{101} = \frac{1273}{2020}, \qquad B - 1 = \frac{64}{101} = \frac{1280}{2020}.$$

Vậy $A < B$. $\blacksquare$  
*(Nhận xét: Việt Hải — tuyên dương các học sinh THCS tại Vĩnh Phúc và Quảng Ngãi.)*

---

### Bài T2/419

*Cho tam giác $ABC$ vuông cân tại $A$. Giả sử trong tam giác có điểm $M$ thỏa mãn $\widehat{MBA} = \widehat{MAC} = \widehat{MCB}$. Tính tỉ số $MA : MB : MC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-10-giai-t2-419.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/419">
  <figcaption>Hình vẽ Bài T2/419</figcaption>
</figure>

**Lời giải.** Kẻ $CN \perp AM$ ($N$ thuộc tia $AM$). Khi đó

$$\widehat{NMC} = \widehat{A_1} + \widehat{C_2} = \widehat{C_1} + \widehat{C_2} = 45^\circ,$$

nên tam giác $MNC$ vuông cân tại $N$, suy ra $MN = CN$.

Lại có $\widehat{B_1} + \widehat{A_2} = \widehat{A_1} + \widehat{A_2} = 90^\circ \Rightarrow \widehat{BMA} = 90^\circ$. Hai tam giác vuông $ABM$ và $CAN$ có $AB = AC$ và $\widehat{B_1} = \widehat{A_1}$ nên $\triangle ABM = \triangle CAN$ (cạnh huyền – góc nhọn), suy ra $MB = AN$ và $MA = CN$.

Do đó $MA = MN = \dfrac{1}{2}AN \Rightarrow MA = \dfrac{1}{2}MB$. Theo định lí Pythagore trong tam giác vuông cân $MNC$, $MC = MN\sqrt{2} = MA\sqrt{2}$.

Vậy $MA : MB : MC = 1 : 2 : \sqrt{2}$. $\blacksquare$  
*(Nhận xét: Nguyễn Xuân Bình — tuyên dương học sinh tại Phú Thọ, Vĩnh Phúc, Nam Định, Hải Phòng, Thanh Hóa, Hà Tĩnh, Quảng Ngãi.)*

---

### Bài T3/419

*Tìm giá trị nhỏ nhất của các số tự nhiên $a, b, c$ thỏa mãn*

$$a + (a+1) + \dots + (a+6) = b + (b+1) + \dots + (b+8) = c + (c+1) + \dots + (c+10).$$

**Lời giải.** Ba tổng lần lượt bằng $7a + 21$, $9b + 36$ và $11c + 55$. Đặt giá trị chung là $k \; (k \in \mathbb{N}, k > 55)$, ta có

$$a = \frac{k}{7} - 3, \qquad b = \frac{k}{9} - 4, \qquad c = \frac{k}{11} - 5.$$

Để $a, b, c \in \mathbb{N}$ đạt giá trị nhỏ nhất thì $k = \operatorname{BCNN}(7, 9, 11) = 693$.

Suy ra $a = 96, \; b = 73, \; c = 58$. $\blacksquare$  
*(Nhận xét: Trần Hữu Nam — tuyên dương học sinh tại Phú Thọ, Bắc Ninh, Nam Định, Hà Tĩnh, Quảng Ngãi.)*

---

### Bài T4/419

*Giải phương trình $6(x-1)\sqrt{x+1} + (x^2+2)(\sqrt{x-1} - 3) = x(x^2+2) \quad (1)$.*

**Lời giải.** Điều kiện $x \ge 1$. Với $x = 1$, vế trái bằng $0$, vế phải bằng $3$, nên $x = 1$ không phải nghiệm. Với $x > 1$, biến đổi (1) thành

$$6(x-1)\sqrt{x+1} = (x^2+2)(x - \sqrt{x-1} + 3). \tag{2}$$

Ta có $x + 3 - 4\sqrt{x-1} = (\sqrt{x-1} - 2)^2 \ge 0 \Rightarrow x - \sqrt{x-1} + 3 \ge 3\sqrt{x-1} \quad (3)$.

Mặt khác $x^2 + 2 - 2\sqrt{x^2-1} = (\sqrt{x^2-1} - 1)^2 + 2 > 0 \Rightarrow x^2 + 2 > 2\sqrt{x^2-1} \quad (4)$.

Nhân vế theo vế của (3) và (4) thu được

$$(x^2+2)(x - \sqrt{x-1} + 3) > 6\sqrt{(x^2-1)(x-1)} = 6(x-1)\sqrt{x+1},$$

mâu thuẫn với (2). Vậy phương trình (1) vô nghiệm. $\blacksquare$  
*(Nhận xét: Phạm Thị Bạch Ngọc — tuyên dương học sinh tại Vĩnh Phúc, Phú Thọ, Thanh Hóa, Hà Tĩnh, TP. Hồ Chí Minh.)*

---

### Bài T5/419

*Cho nửa đường tròn tâm $O$ đường kính $AB$, $M$ là điểm chính giữa cung $\overparen{AB}$, $C$ là một điểm trên nửa đường tròn, $AC$ cắt $MO$ tại $D$. Chứng minh tâm đường tròn ngoại tiếp tam giác $MDC$ luôn nằm trên một đường thẳng cố định khi $C$ di động trên nửa đường tròn.*

**Lời giải** *(theo Chu Văn Trang, lớp 9A, THCS Yên Phong, Bắc Ninh).* Gọi $I$ là tâm đường tròn ngoại tiếp $\triangle MDC$. Xét hai trường hợp:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-11-giai-t5-419-h1.svg' | relative_url }}" alt="Hình 1 lời giải Bài T5/419 khi C thuộc cung MB">
  <figcaption>Hình 1 ($C \in \overparen{MB}$)</figcaption>
</figure>

- **Trường hợp $C \in \overparen{MB}$ (Hình 1):** $\widehat{MID} = 2\widehat{MCD} = 90^\circ$ và $IM = ID$ nên $\triangle MID$ vuông cân tại $I$, suy ra $\widehat{DMI} = 45^\circ$, tức $\widehat{OMI} = 45^\circ = \widehat{OMB}$. Do đó $M, I, B$ thẳng hàng, tức $I \in BM$ cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-12-giai-t5-419-h2.svg' | relative_url }}" alt="Hình 2 lời giải Bài T5/419 khi C thuộc cung MA">
  <figcaption>Hình 2 ($C \in \overparen{MA}$)</figcaption>
</figure>

- **Trường hợp $C \in \overparen{MA}$ (Hình 2):** Tương tự, $\triangle MID$ vuông cân tại $I$ nên $\widehat{DMI} = 45^\circ \Rightarrow \widehat{IMO} = 135^\circ$. Vì $\widehat{OMB} = 45^\circ$ nên $\widehat{IMB} = \widehat{IMO} + \widehat{OMB} = 180^\circ$, suy ra $I, M, B$ thẳng hàng hay $I \in BM$ cố định.

Vậy $I$ luôn nằm trên đường thẳng cố định $BM$. $\blacksquare$  
*(Nhận xét: Nguyễn Thị Thanh — tuyên dương học sinh tại Phú Thọ, Vĩnh Phúc, Hà Nội, Hà Nam, Hà Tĩnh, TP. Hồ Chí Minh, Bình Định.)*

---

### Bài T6/419

*Cho $a, b, c > 0$. Chứng minh rằng*

$$6(a^3 + b^3 + c^3) \ge 18abc + \left(\sqrt[3]{a(b-c)^2} + \sqrt[3]{b(c-a)^2} + \sqrt[3]{c(a-b)^2}\right)^3.$$

**Lời giải.** Ta có hằng đẳng thức

$$a^3 + b^3 + c^3 - 3abc = \frac{1}{2}(a+b+c)\big((a-b)^2 + (b-c)^2 + (c-a)^2\big). \tag{1}$$

- **Trường hợp 1:** $a = b = c$, bất đẳng thức trở thành đẳng thức.
- **Trường hợp 2:** $a, b, c$ không đồng thời bằng nhau. Áp dụng bất đẳng thức AM–GM cho ba số dương và sử dụng (1):

$$\frac{1}{3} + \frac{a}{a+b+c} + \frac{(b-c)^2}{(a-b)^2+(b-c)^2+(c-a)^2} \ge 3\sqrt[3]{\frac{a(b-c)^2}{6(a^3+b^3+c^3-3abc)}}.$$

Thiết lập hai bất đẳng thức tương tự rồi cộng vế theo vế, ta thu được

$$3 \ge 3 \cdot \frac{\sqrt[3]{a(b-c)^2} + \sqrt[3]{b(c-a)^2} + \sqrt[3]{c(a-b)^2}}{\sqrt[3]{6(a^3+b^3+c^3-3abc)}},$$

suy ra điều phải chứng minh. Trong trường hợp 2, dấu đẳng thức không xảy ra. $\blacksquare$  
*(Nhận xét: Nguyễn Thanh Hồng — lưu ý bất đẳng thức trên là hệ quả trực tiếp của bất đẳng thức Hölder; tuyên dương học sinh tại Vĩnh Phúc, Hưng Yên, Thái Bình, Hà Nội, Nghệ An, Đồng Nai.)*

---

### Bài T7/419

*Cho tam giác nhọn $ABC$ không cân có trực tâm $H$ và tâm ngoại tiếp $O$; $D, E$ là chân đường cao từ $A, B$. Gọi $K = OD \cap BE$, $L = OE \cap AD$, $M$ là trung điểm $AB$. Chứng minh $K, L, M$ thẳng hàng khi và chỉ khi $C, D, O, H$ đồng viên.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-13-giai-t7-419.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T7/419">
  <figcaption>Hình vẽ Bài T7/419</figcaption>
</figure>

**Lời giải.** Áp dụng định lí Menelaus cho tam giác $HAB$ với ba điểm $K, L, M$, ta có $K, L, M$ thẳng hàng khi và chỉ khi

$$\frac{\overline{KB}}{\overline{KH}} \cdot \frac{\overline{LH}}{\overline{LA}} \cdot \frac{\overline{MA}}{\overline{MB}} = 1 \Leftrightarrow \frac{\overline{KB}}{\overline{KH}} = -\frac{\overline{LA}}{\overline{LH}}. \tag{1}$$

Ta có $\dfrac{KB}{KH} = \dfrac{S_{BOD}}{S_{HOD}} \; (2)$ và $\dfrac{LA}{LH} = \dfrac{S_{AOE}}{S_{HOE}} \; (3)$. Gọi $R$ là bán kính đường tròn $(O)$, ta tính được

$$S_{AOE} = \frac{1}{2} AE \cdot d(O, AE) = \frac{1}{2} (AB \cos A)(R \cos B) = \frac{1}{2} R \cdot AB \cos A \cos B = S_{BOD}.$$

Từ (2) và (3), hệ thức (1) xảy ra khi và chỉ khi $S_{HOD} = S_{HOE}$, nghĩa là $OH \parallel DE$ hoặc $OH$ đi qua trung điểm $P$ của $DE$.

- Nếu $OH$ đi qua trung điểm $P$ của $DE$, do $CO \perp DE$ (vì tiếp tuyến $\Delta$ tại $C$ song song $DE$), $P$ cũng là trung điểm $HO$, kéo theo $EHDO$ là hình bình hành nên $OD \parallel EH$ và $EO \parallel HD$, trái giả thiết $OD$ cắt $BE$ và $OE$ cắt $AD$.
- Do đó $K, L, M$ thẳng hàng $\Leftrightarrow OH \parallel DE \Leftrightarrow CO \perp OH \Leftrightarrow C, D, O, H$ cùng thuộc đường tròn đường kính $CH$. $\blacksquare$  
*(Nhận xét: Hồ Quang Vinh — bài toán là phát biểu khác của Bài 3 Olympic Quốc gia Serbia 2011; tuyên dương học sinh tại Vĩnh Phúc, Hưng Yên, Hòa Bình, Thái Bình, Thừa Thiên – Huế, Quảng Nam, Lâm Đồng, Đồng Tháp, Bà Rịa – Vũng Tàu, Long An, Bến Tre, Đồng Nai.)*

---

### Bài T8/419

*Tìm tất cả các cặp số nguyên dương $(n, k)$ thỏa mãn $C_{3n}^n = 3^n n^k$.*

**Lời giải.** Ta biến đổi

$$C_{3n}^n = 3^n n^k \Leftrightarrow \frac{(3n)!}{n!(2n)!} = 3^n n^k \Leftrightarrow \frac{(3n-2)!(3n-1)\cdot 3n}{2n^2 (n-1)!(2n-1)!} = 3^n n^k \Leftrightarrow C_{3n-2}^{n-1} = \frac{2 \cdot 3^{n-1} n^{k+1}}{3n-1}.$$

Vì $C_{3n-2}^{n-1} \in \mathbb{Z}$ nên $2 \cdot 3^{n-1} n^{k+1} \;\vdots\; (3n-1)$. Do $\gcd(3, 3n-1) = 1$ và $\gcd(n, 3n-1) = 1$, suy ra $2 \;\vdots\; (3n-1) \Rightarrow 3n - 1 \le 2 \Rightarrow n = 1$.

Với $n = 1$, đẳng thức trở thành $C_3^1 = 3 \cdot 1^k$, đúng với mọi số nguyên dương $k$. Vậy tất cả các cặp cần tìm là $(1, k)$ với $k \in \mathbb{N}^*$. $\blacksquare$  
*(Nhận xét: Nguyễn Anh Dũng — tuyên dương học sinh tại Thái Bình, Nghệ An, Vĩnh Phúc, Hưng Yên, Thanh Hóa.)*

---

### Bài T9/419

*Cho ba số thực dương $a, b, c$ thỏa mãn $15\left(\dfrac{1}{a^2} + \dfrac{1}{b^2} + \dfrac{1}{c^2}\right) = 10\left(\dfrac{1}{ab} + \dfrac{1}{bc} + \dfrac{1}{ca}\right) + 2012$. Tìm giá trị lớn nhất của*

$$P = \frac{1}{\sqrt{5a^2 + 2ab + 2b^2}} + \frac{1}{\sqrt{5b^2 + 2bc + 2c^2}} + \frac{1}{\sqrt{5c^2 + 2ca + 2a^2}}.$$

**Lời giải.** Đặt $x = \dfrac{1}{a}, \; y = \dfrac{1}{b}, \; z = \dfrac{1}{c}$. Từ giả thiết và bất đẳng thức $xy + yz + zx \le x^2 + y^2 + z^2$:

$$15(x^2 + y^2 + z^2) = 10(xy + yz + zx) + 2012 \le 10(x^2 + y^2 + z^2) + 2012 \Rightarrow 5(x^2 + y^2 + z^2) \le 2012.$$

Suy ra $(x + y + z)^2 \le 3(x^2 + y^2 + z^2) \le \dfrac{3 \cdot 2012}{5} \quad (1)$.

Với mọi $a, b > 0$, ta có $5a^2 + 2ab + 2b^2 = (2a+b)^2 + (a-b)^2 \ge (2a+b)^2$. Kết hợp bất đẳng thức $\dfrac{9}{p+q+r} \le \dfrac{1}{p} + \dfrac{1}{q} + \dfrac{1}{r}$ với $(p, q, r) = (a, a, b)$:

$$\frac{1}{\sqrt{5a^2 + 2ab + 2b^2}} \le \frac{1}{2a + b} \le \frac{1}{9}\left(\frac{2}{a} + \frac{1}{b}\right) = \frac{1}{9}(2x + y).$$

Cộng ba bất đẳng thức tương tự và dùng (1):

$$P \le \frac{x + y + z}{3} \le \frac{1}{3}\sqrt{\frac{3 \cdot 2012}{5}} = \sqrt{\frac{2012}{15}}.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = c = \sqrt{\dfrac{15}{2012}}$. Vậy $\max P = \sqrt{\dfrac{2012}{15}}$. $\blacksquare$  
*(Nhận xét: Nguyễn Minh Đức — tuyên dương học sinh THCS tại Phú Thọ, Bắc Ninh, Vĩnh Phúc, Hà Nam, Hà Tĩnh, Bình Định.)*

---

### Bài T10/419

*Tìm tất cả các hàm số $f: \mathbb{R} \to \mathbb{R}$ thỏa mãn $f(x f(y)) + f(f(x) + f(y)) = y f(x) + f(x + f(y)), \; \forall x, y \in \mathbb{R} \quad (1)$.*

**Lời giải.** Dễ thấy $f(x) \equiv 0$ là một nghiệm. Xét $f \not\equiv 0$, tồn tại $a \in \mathbb{R}$ sao cho $f(a) \ne 0$.

Giả sử $f(y_1) = f(y_2)$. Thay $x = a$ và lần lượt $y = y_1, y = y_2$ vào (1), so sánh hai vế ta thu được $y_1 f(a) = y_2 f(a) \Rightarrow y_1 = y_2$, nên $f$ là đơn ánh trên $\mathbb{R}$.

Thay $x = 1, y = 0$ vào (1):

$$f(0) + f(f(0) + f(1)) = f(0) + f(f(1)) \Rightarrow f(f(0) + f(1)) = f(f(1)) \Rightarrow f(0) + f(1) = f(1) \Rightarrow f(0) = 0.$$

Tiếp tục thay $y = 0$ vào (1) và dùng $f(0) = 0$:

$$f(0) + f(f(x)) = 0 + f(x) \Leftrightarrow f(f(x)) = f(x) \Leftrightarrow f(x) = x.$$

Thử lại, $f(x) = x$ thỏa mãn (1). Vậy tất cả các hàm cần tìm là $f(x) \equiv 0$ và $f(x) = x$. $\blacksquare$  
*(Nhận xét: Nguyễn Văn Mậu — tuyên dương đông đảo học sinh THPT trên cả nước.)*

---

### Bài T11/419

*Trên đoạn $[a; b]$ lấy $k$ điểm phân biệt $x_1, x_2, \dots, x_k$. Gọi $d_n = \prod\limits_{i \ne n} |x_n - x_i|$ ($n = 1, \dots, k$). Tìm giá trị nhỏ nhất của $\sum\limits_{n=1}^k \dfrac{1}{d_n}$.*

**Lời giải** *(theo Hoàng Đỗ Kiên, 11A1, THPT chuyên Vĩnh Phúc).* Xét dãy đa thức Chebyshev $\{T_m(x)\}$ xác định bởi $T_0(x) = 1, \; T_1(x) = x, \; T_{m+2}(x) = 2x T_{m+1}(x) - T_m(x)$. Khi đó $\deg T_m = m$, hệ số bậc cao nhất của $T_m$ ($m \ge 1$) là $2^{m-1}$, và $T_m(\cos\varphi) = \cos(m\varphi)$, suy ra $|T_m(x)| \le 1$ với mọi $x \in [-1; 1]$ (1).

Đặt $t_n = \dfrac{2x_n - b - a}{b - a} \in [-1; 1]$, suy ra $|x_n - x_i| = \dfrac{b-a}{2}|t_n - t_i| \quad (2)$.

Khai triển nội suy Lagrange cho $T_{k-1}(t)$ tại $k$ nút $t_1, \dots, t_k$:

$$T_{k-1}(t) = \sum_{n=1}^k T_{k-1}(t_n) \prod_{\substack{i=1 \\ i \ne n}}^k \frac{t - t_i}{t_n - t_i}.$$

Đồng nhất hệ số của $t^{k-1}$ hai vế và áp dụng (1):

$$2^{k-2} = \sum_{n=1}^k \frac{T_{k-1}(t_n)}{\prod_{i \ne n} (t_n - t_i)} \le \sum_{n=1}^k \frac{|T_{k-1}(t_n)|}{\prod_{i \ne n} |t_n - t_i|} \le \sum_{n=1}^k \frac{1}{\prod_{i \ne n} |t_n - t_i|}. \tag{3}$$

Kết hợp (2) và (3):

$$\sum_{n=1}^k \frac{1}{d_n} = \left(\frac{2}{b-a}\right)^{k-1} \sum_{n=1}^k \frac{1}{\prod_{i \ne n} |t_n - t_i|} \ge \left(\frac{2}{b-a}\right)^{k-1} 2^{k-2} = \frac{1}{2}\left(\frac{4}{b-a}\right)^{k-1}.$$

Đẳng thức xảy ra khi $t_n = \cos\dfrac{(n-1)\pi}{k-1}$, tức $x_n = \dfrac{b-a}{2}\left(\cos\dfrac{(n-1)\pi}{k-1} + 1\right) + a$ (hay theo chỉ số $n = 0, \dots, k-1$). $\blacksquare$  
*(Nhận xét: Đặng Hùng Thắng — duy nhất bạn Hoàng Đỗ Kiên cho đáp số chính xác.)*

---

### Bài T12/419

*Cho tam giác $ABC$ và điểm $M$ bất kì trong mặt phẳng. Chứng minh rằng*

$$\frac{MA}{BC} + \frac{MB}{CA} + \frac{MC}{AB} \ge \frac{BC + CA + AB}{MA + MB + MC}.$$

**Lời giải.** Kí hiệu $a = BC, \; b = CA, \; c = AB$ và dùng $\sum, \prod$ cho tổng, tích đối xứng.

- **Bổ đề 1 (Điểm Fermat).** Nếu $\max\{A, B, C\} < 120^\circ$ thì tồn tại điểm Fermat $T$ trong tam giác với $\widehat{BTC} = \widehat{CTA} = \widehat{ATB} = 120^\circ$ sao cho $\sum MA$ nhỏ nhất tại $M \equiv T$. Nếu $\max\{A, B, C\} \ge 120^\circ$ (chẳng hạn $A \ge 120^\circ$) thì $\sum MA \ge b + c$ với đẳng thức khi $M \equiv A$.
- **Bổ đề 2.** $\left(\sum \dfrac{MA}{a}\right)^2 \ge \dfrac{(\sum a^2)^2}{\sum b^2 c^2}$.  
  *Chứng minh.* Với mọi $x, y, z \in \mathbb{R}$, khai triển $\left(\sum x \overrightarrow{MA}\right)^2 \ge 0$ kết hợp $2\overrightarrow{MB}\cdot\overrightarrow{MC} = MB^2 + MC^2 - a^2$ cho $(\sum x)(\sum x MA^2) \ge \sum yz a^2$.
  - Chọn $x = \dfrac{a}{MA}, \; y = \dfrac{b}{MB}, \; z = \dfrac{c}{MC}$ được $\sum \dfrac{MB \cdot MC}{bc} \ge 1$.
  - Chọn $x = \dfrac{1}{a^2}, \; y = \dfrac{1}{b^2}, \; z = \dfrac{1}{c^2}$ được $\sum \dfrac{MA^2}{a^2} \ge \dfrac{\sum a^4}{\sum b^2 c^2}$.
  Do đó $\left(\sum \dfrac{MA}{a}\right)^2 = \sum \dfrac{MA^2}{a^2} + 2\sum \dfrac{MB \cdot MC}{bc} \ge \dfrac{\sum a^4}{\sum b^2 c^2} + 2 = \dfrac{(\sum a^2)^2}{\sum b^2 c^2}$.
- **Bổ đề 3.** $\dfrac{(\sum a^2)^2}{\sum b^2 c^2} \ge \dfrac{(\sum a)^2}{(\sum MA)^2}$.  
  *Chứng minh.*
  - *Trường hợp 1:* $\max\{A, B, C\} < 120^\circ$. Gọi $T$ là điểm Fermat, đặt $x = TA, y = TB, z = TC$ và chuẩn hóa $\sum x = 1$; đặt $m = \sum yz \le \dfrac{1}{3}$, $n = \prod x$. Theo định lí côsin trong $\triangle BTC$: $a^2 = y^2 + yz + z^2 = 1 - m - x$, tương tự $b^2 = 1 - m - y$, $c^2 = 1 - m - z$. Từ đó $\sum a^2 = 2 - 3m$, $\sum b^2 c^2 = 1 - 3m + 3m^2$, $\prod a^2 = m^2 - m^3 - n < m^2 - m^3$.
    - Nếu $\dfrac{1}{4} \le m \le \dfrac{1}{3}$: $(\sum a)^2 \le 2 - 3m + 2\sqrt{3(1-3m+3m^2)} \le 6 - 12m + 9m^2$, suy ra $(\sum a^2)^2 - (\sum b^2 c^2)(\sum a)^2 \ge (1-3m)\big(m^3 + 2(4m-1)(m-1)^2\big) \ge 0$.
    - Nếu $0 < m < \dfrac{1}{4}$: đánh giá $\sum bc \le \sqrt{\sum b^2 c^2 + 2\sqrt{3(\prod a^2)(\sum a^2)}} \le \dfrac{2 + 2m - 3m^2}{2} \Rightarrow (\sum a)^2 < 4 - m - 3m^2$, suy ra $(\sum a^2)^2 - (\sum b^2 c^2)(\sum a)^2 > m(1-4m)\big((1+m-2m^2) + m^3\big) > 0$.
  - *Trường hợp 2:* $A \ge 120^\circ$. Theo Bổ đề 1, $\sum MA \ge b + c$. Biến đổi trực tiếp:
    $$\frac{(\sum a^2)^2}{\sum b^2 c^2} - \frac{(\sum a)^2}{(b+c)^2} = (b+c-a)\left(\frac{a+3(b+c)}{(b+c)^2} - \frac{(a^2-(b-c)^2)(a+b+c)}{\sum b^2 c^2}\right) > (b+c-a)\left(\frac{a+3(b+c)}{(b+c)^2} - \frac{2(a+b+c)}{(b+c)^2}\right) = \left(\frac{b+c-a}{b+c}\right)^2 \ge 0.$$

Kết hợp Bổ đề 2 và Bổ đề 3 thu được $\sum \dfrac{MA}{BC} \ge \dfrac{\sum BC}{\sum MA}$. Đẳng thức xảy ra khi $\triangle ABC$ đều và $M$ là tâm của tam giác. $\blacksquare$  
*(Nhận xét: Nguyễn Minh Hà — bài toán khó, chưa có bạn đọc giải đúng.)*

---

### Bài L1/419

*Một người bơi thẳng từ điểm $A$ ở bờ sông sang điểm đối diện $B$ bên bờ kia ($AB = L = 100\,\text{m}$) với vận tốc ban đầu so với nước $v_0 = 2\,\text{m/s}$. Nước chảy đều với vận tốc $v_n = 1\,\text{m/s}$. Biết vận tốc bơi so với nước giảm đều theo khoảng cách $x$ từ $A$ và khi đến $B$ còn $1\,\text{m/s}$. Tính thời gian qua sông.*

**Lời giải.** Vận tốc so với bờ hướng từ $A$ sang $B$ có độ lớn $v = \sqrt{v_b^2 - v_n^2} = \sqrt{v_b^2 - 1}$.

Vì $v_b = v_0 - kx$, tại $x = 0$ có $v_0 = 2\,\text{m/s}$, tại $x = 100\,\text{m}$ có $v_b = 1\,\text{m/s}$ nên $k = \dfrac{1}{100}$ và $v_b = 2 - \dfrac{x}{100}$.

Từ $dt = \dfrac{dx}{v}$, thời gian qua sông là

$$t = \int_0^{100} \frac{dx}{\sqrt{\left(2 - \dfrac{x}{100}\right)^2 - 1}} = 100 \int_1^2 \frac{du}{\sqrt{u^2 - 1}} = 100 \ln\!\left(u + \sqrt{u^2 - 1}\right)\Big|_1^2 = 100 \ln(2 + \sqrt{3}) = 50\ln(7 + 4\sqrt{3}) \approx 131{,}7\,\text{s}. \quad \blacksquare$$

*(Nhận xét: Nguyễn Xuân Quang — tuyên dương bạn Phạm Đức Huy, TP. Hồ Chí Minh và Huỳnh Thanh Dư, Đồng Tháp.)*

---

### Bài L2/419

*Cho mạch cầu như hình vẽ với $R_1 = 2\,\Omega, R_2 = 3\,\Omega, R_3 = 13\,\Omega, R_4 = 4\,\Omega, R_5 = 6\,\Omega$; điện trở các ampe kế $a, a'$ không đáng kể; ampe kế $a$ chỉ $I = 0{,}7\,\text{A}$.*

1) *Tìm cường độ dòng điện qua các điện trở $R_1, R_2, R_3, R_4, R_5$ và điện áp $U_{AB}$.*
2) *Giữ nguyên $U_{AB}$, thay $R_4$ bằng $R$ để ampe kế $a'$ chỉ $0$ (cầu cân bằng). Tìm $R$ và số chỉ ampe kế $a$.*
3) *Cầu có còn cân bằng không khi thay đổi $U_{AB}$ hoặc $I$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/423/figures/fig-14-giai-l2-419.svg' | relative_url }}" alt="Sơ đồ mạch cầu Bài L2/419">
  <figcaption>Sơ đồ mạch cầu Bài L2/419</figcaption>
</figure>

**Lời giải.**

1) Tại nút $A$: $I = I_1 + I_2$ (1). Với vòng kín $ACDA$: $R_1 I_1 + R_5 I_5 - R_2 I_2 = 0$ (2). Từ (1) và (2) suy ra $I_1 = \dfrac{R_2 I - R_5 I_5}{R_1 + R_2}$ (3).

Tương tự tại nút $B$: $I_3 = \dfrac{R_4 I + R_5 I_5}{R_3 + R_4}$ (4). Giả sử $I_5$ đi từ $C$ đến $D$, tại nút $C$ có $I_1 - I_3 = I_5$ (5).

Từ (3), (4), (5) thu được

$$I_5 = \frac{(R_2 R_3 - R_1 R_4)I}{(R_1 + R_2)(R_3 + R_4) + R_5(R_1 + R_2 + R_3 + R_4)} = \frac{(3\cdot 13 - 2\cdot 4)\cdot 0{,}7}{(2+3)(13+4) + 6(2+3+13+4)} = 0{,}1\,\text{A}.$$

Thay ngược vào các hệ thức:

- $I_1 = \dfrac{3 \cdot 0{,}7 - 6 \cdot 0{,}1}{2 + 3} = 0{,}3\,\text{A}$;
- $I_2 = I - I_1 = 0{,}4\,\text{A}$;
- $I_3 = I_1 - I_5 = 0{,}2\,\text{A}$;
- $I_4 = I_2 + I_5 = 0{,}5\,\text{A}$;
- $U_{AB} = R_1 I_1 + R_3 I_3 = 2 \cdot 0{,}3 + 13 \cdot 0{,}2 = 3{,}2\,\text{V}$.

2) Để cầu cân bằng ($I_5 = 0$), điều kiện là $\dfrac{R_1}{R_2} = \dfrac{R_3}{R} \Rightarrow R = \dfrac{R_2 R_3}{R_1} = \dfrac{3 \cdot 13}{2} = 19{,}5\,\Omega \quad (7)$.

Khi đó $R_{AB} = \dfrac{(R_1 + R_3)(R_2 + R)}{R_1 + R_2 + R_3 + R} = 9\,\Omega$, nên số chỉ ampe kế $a$ là $I = \dfrac{U_{AB}}{R_{AB}} = \dfrac{3{,}2}{9}\,\text{A}$.

3) Điều kiện cân bằng (7) không phụ thuộc $U_{AB}$ hay $I$, nên khi thay đổi $U_{AB}$ hoặc $I$ thì $I_5$ vẫn bằng $0$, cầu vẫn cân bằng. $\blacksquare$  
*(Nhận xét: Nguyễn Văn Thuận — tuyên dương học sinh tại Nam Định, Đồng Tháp, Hưng Yên, Nghệ An.)*
