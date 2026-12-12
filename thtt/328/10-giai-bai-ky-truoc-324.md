---
layout: thtt_article
title: "Giải bài kì trước (Các bài của số 324)"
slug: "10-giai-bai-ky-truoc-324"
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 328
month: "10"
year: 2004
magazine_pages: "14–19"
pages: "14–19"
lang: vi
permalink: /thtt/328/10-giai-bai-ky-truoc-324/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/photos/banner-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kì trước">
</figure>

### Bài T1/324 (Lớp 6)

*Số $2^{100}$ có bao nhiêu chữ số? Tìm chữ số đầu tiên bên trái của số đó.*

**Lời giải.** Ta có $2^{10} = 1024 > 10^3 \Rightarrow 2^{100} > 10^{30}$ (1).

Mặt khác: $2^{10} = 1024 < 1025 \Rightarrow \dfrac{2^{100}}{10^{30}} = \left(\dfrac{2^{10}}{10^3}\right)^{10} < \left(\dfrac{1025}{1000}\right)^{10} = \left(\dfrac{41}{40}\right)^{10}$.

Lưu ý rằng, nếu $0 < b < a$ thì $ab + b < ab + a \Rightarrow b(a + 1) < a(b + 1) \Rightarrow \dfrac{a + 1}{b + 1} < \dfrac{a}{b}$. Sử dụng BĐT trên, ta được:

$$\frac{41}{40} < \frac{40}{39} < \frac{39}{38} < \dots < \frac{32}{31} < \frac{31}{30}.$$

Do đó:

$$\frac{2^{100}}{10^{30}} < \left(\frac{41}{40}\right)^{10} < \frac{40}{39} \cdot \frac{39}{38} \cdots \frac{32}{31} \cdot \frac{31}{30} = \frac{4}{3} < 2 \Rightarrow 2^{100} < 2 \cdot 10^{30} \quad (2)$$

Từ (1) và (2), ta có $10^{30} < 2^{100} < 2 \cdot 10^{30}$ (3). Vậy $2^{100}$ có 31 chữ số và chữ số đầu tiên bên trái là 1.

*Nhận xét.* Có thể chứng minh (2) bằng cách: $2^{10} = 1024 < 1050 \Rightarrow 2^{11} < 2100 = 21 \cdot 10^2 \Rightarrow 2^{33} < (21 \cdot 10^2)^3 = 9261 \cdot 10^6 < 10^{10} \Rightarrow 2^{99} < 10^{30} \Rightarrow 2^{100} < 2 \cdot 10^{30}$.

*Nguyễn Anh Dũng*

---

### Bài T2/324 (Lớp 7)

*Cho tam giác $ABC$ có $\widehat{ABC} = 70^\circ, \widehat{ACB} = 50^\circ$. Trên cạnh $AC$ lấy điểm $M$ sao cho $\widehat{ABM} = 20^\circ$. Trên cạnh $AB$ lấy điểm $N$ sao cho $\widehat{ACN} = 10^\circ$. Gọi $P$ là giao điểm của $BM$ và $CN$. Chứng minh rằng $MN = 2PM$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-t2.svg' | relative_url }}" alt="Hình vẽ bài T2/324 — Dựng tam giác đều BCQ">
  <figcaption>Hình bài T2/324</figcaption>
</figure>

**Lời giải.** Dựng tam giác đều $BCQ$ ($Q, A$ cùng nằm trên nửa mặt phẳng bờ $BC$). Từ giả thiết bài toán có $\widehat{MBC} = \widehat{MCB} = 50^\circ$ suy ra $\triangle MBC$ cân tại $M \Rightarrow MB = MC$, kết hợp với $QB = QC$ có $\triangle QMB = \triangle QMC$ (c.c.c), dẫn đến $\widehat{MQC} = \widehat{MQB} = 30^\circ$ (1).

Vì $\widehat{NBC} = 70^\circ, \widehat{NCB} = 40^\circ$ nên $\widehat{BNC} = 70^\circ$, từ đó $\triangle CNB$ cân tại $C \Rightarrow CN = CB = CQ$. Xét hai tam giác $CMN$ và $CMQ$ có $CN = CQ$, $CM$ chung, $\widehat{NCM} = \widehat{QCM} = 10^\circ$ do đó $\triangle CMN = \triangle CMQ$, từ (1) có $\widehat{MNC} = \widehat{MQC} = 30^\circ$ (2).

Cũng từ giả thiết bài ra ta thấy $\triangle MNP$ vuông tại $P$; gọi $I$ là trung điểm của $MN$ thì do $\widehat{MNC} = 30^\circ$ (theo (2)) suy ra $\triangle MIP$ đều $\Rightarrow PM = IM = \dfrac{1}{2}MN$, hay $MN = 2PM$ (đpcm).

*Hồ Quang Vinh*

---

### Bài T3/324

*Giải hệ phương trình $\begin{cases} x^3 + y = 2 \quad (1) \\ y^3 + x = 2 \quad (2) \end{cases}$.*

**Lời giải** *(của bạn Lê Xuân Thống Nhất, 9B, THCS Nhữ Bá Sỹ, Hoằng Hóa, Thanh Hóa)*. Lấy (1) trừ (2) ta được $(x - y)(x^2 + xy + y^2 - 1) = 0$. Có 2 trường hợp:

- a) $x - y = 0 \iff x = y$. Thay vào (1) ta được $x^3 + x - 2 = 0 \iff (x - 1)(x^2 + x + 2) = 0 \iff x - 1 = 0$ (do $x^2 + x + 2 = (x + \frac{1}{2})^2 + \frac{7}{4} > 0$) $\Rightarrow x = y = 1$ là một nghiệm của hệ đã cho.
- b) $x^2 + xy + y^2 - 1 = 0 \iff x^2 + xy + y^2 = 1$ (3). Nhận xét rằng nếu $x \le 0$ thì từ (1) suy ra $y \ge 2 \Rightarrow x^2 + xy + y^2 = \left(x + \frac{y}{2}\right)^2 + \frac{3y^2}{4} \ge \frac{3 \cdot 2^2}{4} > 1$, trái với (3), do đó $x > 0$. Lập luận tương tự, ta cũng có $y > 0$. Vì vậy, từ (3) suy ra $y^2 < 1 \Rightarrow y < 1$. Kết hợp với (1) ta có $x^3 > 1 \Rightarrow x > 1 \Rightarrow x^2 + xy + y^2 > x^2 > 1$, trái với (3).

Vậy hệ phương trình có nghiệm duy nhất $(x, y) = (1, 1)$.

*Trần Hữu Nam*

---

### Bài T4/324

*Chứng minh bất đẳng thức*

$$\sqrt{a^4 + b^4 + c^4} + \sqrt{a^2b^2 + b^2c^2 + c^2a^2} \ge \sqrt{a^3b + b^3c + c^3a} + \sqrt{ab^3 + bc^3 + ca^3}$$

*trong đó $a, b, c$ là các số thực không âm.*

**Lời giải.** Theo bất đẳng thức Cô-si ta có:

$$\sqrt{a^4 + b^4 + c^4} + \sqrt{a^2b^2 + b^2c^2 + c^2a^2} \ge 2\sqrt[4]{(a^4 + b^4 + c^4)(a^2b^2 + b^2c^2 + c^2a^2)} \quad (1)$$

Áp dụng bất đẳng thức Bu-nhi-a-cốp-xki cho các bộ ba số $(a^2; b^2; c^2)$ và $(ab; bc; ca)$ ta được:

$$(a^4 + b^4 + c^4)(a^2b^2 + b^2c^2 + c^2a^2) \ge (a^3b + b^3c + c^3a)^2 \implies \sqrt[4]{(a^4 + b^4 + c^4)(a^2b^2 + b^2c^2 + c^2a^2)} \ge \sqrt{a^3b + b^3c + c^3a} \quad (2)$$

Tương tự, áp dụng BĐT Bu-nhi-a-cốp-xki cho các bộ ba số $(b^2; c^2; a^2)$ và $(ab, bc, ca)$ ta được:

$$\sqrt[4]{(b^4 + c^4 + a^4)(a^2b^2 + b^2c^2 + c^2a^2)} \ge \sqrt{ab^3 + bc^3 + ca^3} \quad (3)$$

Cộng hai vế của (2) và (3) ta được:

$$2\sqrt[4]{(a^4 + b^4 + c^4)(a^2b^2 + b^2c^2 + c^2a^2)} \ge \sqrt{a^3b + b^3c + c^3a} + \sqrt{ab^3 + bc^3 + ca^3} \quad (4)$$

Từ (1) và (4) ta suy ra điều phải chứng minh.

*Phan Doãn Thoại*

---

### Bài T5/324

*Cho tam giác $ABC$ vuông tại $A$. Với mỗi điểm $K$ trên cạnh $AC$ dựng đường tròn tâm $K$ tiếp xúc với $BC$ tại $E$. Dựng $BD$ tiếp xúc với đường tròn tâm $K$ tại $D$ (khác $E$). Gọi $M, N, P$ và $Q$ lần lượt là trung điểm của $AK, AD, BD$ và $MP$. Gọi $S$ là giao điểm của hai đường thẳng $QN$ và $BD$. Hỏi điểm $S$ chạy trên đường nào khi $K$ di động trên cạnh $AC$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-t5.svg' | relative_url }}" alt="Hình vẽ bài T5/324 — Quỹ tích điểm S là tia FA chứa trung tuyến AF">
  <figcaption>Hình bài T5/324</figcaption>
</figure>

**Lời giải.** Khi $K$ trùng $A$ thì $BD \parallel DN$ nên không tồn tại điểm $S$. Khi $K$ trùng $C$ thì ta có "đường tròn điểm $C$", lúc đó $S$ trùng với trung điểm của $BC$. Khi $K$ trùng với giao điểm $H$ của $AC$ và phân giác của góc $B$ thì $D, N, S$ trùng với $A$.

Ta xét trường hợp $K$ nằm trong $HC$ (trường hợp $K$ nằm trong $AH$ chứng minh tương tự). Gọi $I$ là trung điểm của $BK$, ta có $MI$ và $PN$ lần lượt là các đường trung bình của tam giác $ABK$ và $ABD$, do đó $MI = PN = \dfrac{1}{2}AB$ và $MI \parallel PN \parallel AB$, suy ra tứ giác $MIPN$ là hình bình hành $\Rightarrow$ trung điểm $Q$ của đường chéo $PM$ cũng là trung điểm của $IN$. Từ đó suy ra bốn điểm $I, S, Q, N$ thẳng hàng.

Trong các tam giác vuông $ABK$ và $DBK$ ta có $IA = ID = \dfrac{1}{2}BK \Rightarrow \triangle IAD$ cân tại $I \Rightarrow IN$ là đường trung trực của $AD$. Vì $S \in IN$ nên $\triangle SAD$ cân tại $S \Rightarrow \widehat{SAD} = \widehat{SDA}$ (1). Dễ thấy tứ giác $ABKD$ nội tiếp nên $\widehat{ADB} = \widehat{AKB}$ (2). Từ (1) và (2) suy ra $\widehat{SAD} = \widehat{AKB} \iff \widehat{FAC} + \widehat{KAD} = \widehat{C} + \widehat{B_1}$ ($F$ là giao điểm $AS$ và $BC$).

Ta lại có $\widehat{B_1} = \widehat{B_2}$ (tính chất tiếp tuyến), $\widehat{KAD} = \widehat{B_2}$ (tứ giác $ABKD$ nội tiếp). Suy ra $\widehat{FAC} = \widehat{C} \Rightarrow FA = FC$. Dễ thấy $\widehat{FBA} = 90^\circ - \widehat{C} = \widehat{FAB} \Rightarrow \triangle FAB$ cân tại $F \Rightarrow FA = FB$, từ đó $F$ là trung điểm của $BC$ (cố định). Vậy $S$ thuộc trung tuyến $AF$ của tam giác $ABC$.

Để ý rằng tia $BD$ và tia $BA$ luôn ở cùng phía đối với đường thẳng $BC$ nên khi $K$ nằm trong đoạn $AH$ thì $S$ nằm cùng phía với $A$ trong nửa mặt phẳng bờ $AC$. Ta đi tới kết luận: *Khi $K$ di động trên cạnh $AC$ ($K \ne A$) thì điểm $S$ chạy trên tia $FA$, chứa trung tuyến $AF$ của $\triangle ABC$.*

*Nguyễn Xuân Bình*

---

### Bài T6/324

*Cho đa thức $f(x)$ bậc 2003 và $f(k) = \dfrac{k^2}{k + 1}$ với $k = 1, 2, 3, \dots, 2004$. Hãy tính $f(2005)$.*

**Lời giải.** Xét đa thức $g(x) = (x + 1)f(x) - x^2$. Khi đó bậc của $g(x)$ là $2004$ và $g(k) = 0$ ứng với $k = 1, 2, \dots, 2004$. Vậy nên:

$$g(x) = a(x - 1)(x - 2)\cdots(x - 2004).$$

Từ điều kiện $g(-1) = -1$ ta thu được $-1 = a(-2)(-3)\cdots(-2005)$ hay $a = -\dfrac{1}{2005!}$. Do đó $g(x) = -\dfrac{(x - 1)(x - 2)\cdots(x - 2004)}{2005!}$. Vậy nên:

$$f(2005) = \frac{g(2005) + 2005^2}{2005 + 1} = \frac{-1 + 2005^3}{2005 \cdot 2006}.$$

*Nguyễn Văn Mậu*

---

### Bài T7/324

*Chứng minh rằng $4x^2 + 4y^2 \le xy + yz + zx + 5z^2$, trong đó $x, y, z$ là các số thực dương thỏa mãn điều kiện $x \le y \le z$. Đẳng thức xảy ra khi nào?*

**Lời giải.** Từ giả thiết $0 < x \le y \le z$ ta suy ra $x^2 \le xy \le zx \le yz \le z^2$ và $y^2 \le z^2$.

Do đó $4x^2 + 4y^2 \le xy + zx + yz + z^2 + 4z^2 = xy + yz + zx + 5z^2$.

Đẳng thức xảy ra khi và chỉ khi $x = y = z$.

*Nguyễn Minh Đức*

---

### Bài T8/324

*Gọi $r_a, r_b, r_c$ lần lượt là các bán kính đường tròn bàng tiếp góc $A, B, C$ của tam giác $ABC$. Chứng minh rằng:*

$$r_a \sin(A/2) + r_b \sin(B/2) + r_c \sin(C/2) \le \frac{r_a^3 + r_b^3 + r_c^3}{6}\left(\frac{1}{r_a^2} + \frac{1}{r_b^2} + \frac{1}{r_c^2}\right) \quad (*)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-t8.svg' | relative_url }}" alt="Hình vẽ bài T8/324 — Tam giác DEF và ba vectơ đơn vị e1, e2, e3">
  <figcaption>Hình bài T8/324</figcaption>
</figure>

**Lời giải.** Gọi $\alpha, \beta, \gamma$ lần lượt là số đo các góc $A, B$ và $C$ của tam giác $ABC$. Xét tam giác $DEF$ có $\widehat{D} = \frac{1}{2}(\beta + \gamma)$, $\widehat{E} = \frac{1}{2}(\gamma + \alpha)$, $\widehat{F} = \frac{1}{2}(\alpha + \beta)$. Chẳng hạn, các tia phân giác trong $AD, BE, CF$ lần lượt cắt đường tròn ngoại tiếp $\triangle ABC$ tại $D, E, F$ thì $\triangle DEF$ thỏa mãn điều kiện đó. Trên các cạnh $EF, FD, DE$ lần lượt đặt các vectơ đơn vị $\vec{e}_1 = \dfrac{\overrightarrow{EF}}{EF}$, $\vec{e}_2 = \dfrac{\overrightarrow{FD}}{FD}$, $\vec{e}_3 = \dfrac{\overrightarrow{DE}}{DE}$, thế thì ta có $\cos(\vec{e}_1, \vec{e}_2) = -\cos F$, $\cos(\vec{e}_2, \vec{e}_3) = -\cos D$, $\cos(\vec{e}_3, \vec{e}_1) = -\cos E$.

Xuất phát từ việc xét vectơ $\dfrac{1}{r_a}\vec{e}_1 + \dfrac{1}{r_b}\vec{e}_2 + \dfrac{1}{r_c}\vec{e}_3$, ta được:

$$\left(\frac{1}{r_a}\vec{e}_1 + \frac{1}{r_b}\vec{e}_2 + \frac{1}{r_c}\vec{e}_3\right)^2 \ge 0 \iff \frac{1}{r_a^2} + \frac{1}{r_b^2} + \frac{1}{r_c^2} + 2\left(\frac{1}{r_b r_c}\vec{e}_2 \cdot \vec{e}_3 + \frac{1}{r_c r_a}\vec{e}_3 \cdot \vec{e}_1 + \frac{1}{r_a r_b}\vec{e}_1 \cdot \vec{e}_2\right) \ge 0 \quad (1)$$
$$\iff \frac{1}{r_b r_c}\cos D + \frac{1}{r_c r_a}\cos E + \frac{1}{r_a r_b}\cos F \le \frac{1}{2}\left(\frac{1}{r_a^2} + \frac{1}{r_b^2} + \frac{1}{r_c^2}\right) \quad (2)$$
$$\iff r_a\sin\frac{A}{2} + r_b\sin\frac{B}{2} + r_c\sin\frac{C}{2} \le \frac{1}{2}r_a r_b r_c\left(\frac{1}{r_a^2} + \frac{1}{r_b^2} + \frac{1}{r_c^2}\right) \quad (3)$$

Mặt khác, theo BĐT Cô-si, ta có $r_a r_b r_c \le \dfrac{1}{3}(r_a^3 + r_b^3 + r_c^3)$ (4). Đối chiếu (3) và (4) ta thu được BĐT (*) cần tìm. Đẳng thức xảy ra khi và chỉ khi tam giác $ABC$ đều.

*Nguyễn Đăng Phất*

---

### Bài L1/324

*Một thang gấp hình chữ A, độ dài hai nhánh $CA = CE = 2{,}5\text{m}$, với $C$ là một bản lề. Buộc hai trung điểm $B$ của $CA$ và $D$ của $CE$ bằng một sợi dây $BD = 0{,}7\text{m}$. Một người khối lượng $m = 60\text{kg}$ đứng tại bậc thang $M$ ($CM = 1\text{m}$). Hãy tính: a) Lực căng của sợi dây $BD$; b) Các lực $\vec{P}_A$ và $\vec{P}_E$ do mặt sàn tác dụng lên các chân thang $A$ và $E$. Cho biết $g = 10\text{m/s}^2$, mặt sàn $AE$ nằm ngang. Bỏ qua ma sát giữa mặt sàn và các chân thang $A, E$ và ma sát tại $C$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-l1-a.svg' | relative_url }}" alt="Hình vẽ thang gấp chữ A bài L1/324">
  <figcaption>Hình 1 — Thang gấp chữ A</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-l1-b.svg' | relative_url }}" alt="Phân tích lực tác dụng lên thang gấp bài L1/324">
  <figcaption>Hình 2 — Phân tích lực</figcaption>
</figure>

**Lời giải.** Xem khối lượng thang không đáng kể. Phân tích trọng lực $\vec{P}$ ($P = mg$) của người ra hai thành phần $\vec{R}_A$ theo phương $MA$ và $\vec{R}_E$ theo phương $ME$ thì $\vec{P} = \vec{R}_A + \vec{R}_E$ (1).

Chiếu (1) lên hai trục $Cx$ và $Cy$, tìm được $R_{Ax} = -R_{Ex}$ (2) và $P = R_{Ay} + R_{Ey}$ (3).

Xét mômen đối với trục qua $C$ vuông góc với mặt phẳng hình vẽ, từ đó tìm được:

$$R_{Ay} = 420\text{ (N)}; \quad R_{Ey} = 180\text{ (N)}; \quad R_{Ax} = R_{Ay}\operatorname{tg}\frac{C}{2} = 122{,}5\text{ (N)}; \quad R_{Ex} = -122{,}5\text{ (N)}.$$

Do đó $R_A = 437{,}5\text{ (N)}$ và $R_E = 217{,}7\text{ (N)}$. Xét lực căng $T$ của dây $BD$, ta có $T = 2R_{Ax} = 245\text{ (N)}$.

Như vậy các lực $\vec{P}_A$ và $\vec{P}_E$ do mặt sàn tác dụng lên các chân thang $A$ và $E$ có hướng tương ứng theo chiều từ $A$ đến $C$ và từ $E$ đến $M$, và có độ lớn tương ứng là $P_A = R_A = 437{,}5\text{ (N)}$ và $P_E = R_E = 217{,}7\text{ (N)}$.

*Mai Anh*

---

### Bài L2/324

*Hai hạt cườm giống nhau, mỗi hạt có khối lượng $m$ được luồn vào một vòng mảnh, cứng có khối lượng $M$. Vòng được đặt thẳng đứng trên mặt phẳng nằm ngang. Hai hạt cườm bắt đầu trượt không ma sát, không vận tốc đầu từ điểm cao nhất của vòng.*

a) Xác định lực do mỗi hạt cườm tác dụng lên vòng khi chúng ở vị trí mà bán kính nối vật với tâm vòng tròn hợp với phương thẳng đứng một góc $\alpha$.
b) Tìm điều kiện $\dfrac{M}{m}$ để vòng có thể nảy lên.
c) Giả sử điều kiện ở câu b được thỏa mãn. Hãy xác định góc $\alpha$ khi vòng bắt đầu nảy lên.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/328/figures/gbkt-l2.svg' | relative_url }}" alt="Hình vẽ bài L2/324 — Hai hạt cườm trượt trên vòng tròn mảnh">
  <figcaption>Hình bài L2/324</figcaption>
</figure>

**Lời giải.** Mỗi hạt cườm chịu tác dụng của trọng lực $\vec{P}$ ($P = mg$) và phản lực $\vec{N}$ của vòng. Áp dụng định luật II Niu-tơn và định luật bảo toàn cơ năng ta có:

$$P\cos\alpha - N = \frac{mv^2}{R} \quad (1); \qquad \frac{mv^2}{2} = mgR(1 - \cos\alpha) \quad (2).$$

Từ đó rút ra $N = mg(3\cos\alpha - 2)$ (3). Như vậy mỗi hạt cườm tác dụng lên vòng một lực đặt tại tâm $O$, có hướng theo chiều từ $m$ đến $O$ và có độ lớn $N' = -N = mg(2 - 3\cos\alpha)$ (4).

Hợp lực do hai hạt cườm tác dụng lên vòng theo phương thẳng đứng có độ lớn bằng $2N'\cos\alpha = mg\cos\alpha(2 - 3\cos\alpha)$. Để vòng có thể nâng lên thì phải có:

$$2N'\cos\alpha \ge Mg \quad (5) \implies 4mg\cos\alpha - 6mg\cos^2\alpha \ge Mg.$$

Xét trường hợp giới hạn: $6\cos^2\alpha - 4\cos\alpha + \dfrac{M}{m} = 0$ (6).

Để phương trình này có nghiệm thì $\Delta' = 4 - 6\dfrac{M}{m} \ge 0 \Rightarrow \dfrac{M}{m} \le \dfrac{2}{3}$ (7).

Từ phương trình (6) tìm được $\cos\alpha = \dfrac{1 + \sqrt{1 - \frac{3M}{2m}}}{3}$ (loại nghiệm $\cos\alpha = \dfrac{1 - \sqrt{1 - \frac{3M}{2m}}}{3}$).

*Mai Anh*
