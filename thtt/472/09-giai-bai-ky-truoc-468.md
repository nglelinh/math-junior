---
layout: thtt_article
title: "Giải bài kì trước (Các bài của Số 468)"
slug: 09-giai-bai-ky-truoc-468
section: "Giải bài kì trước"
author: "Nhiều tác giả"
issue: 472
month: "10"
year: 2016
magazine_pages: "18–26"
pages: [20, 21, 22, 23, 24, 25, 26, 27, 28]
lang: vi
permalink: /thtt/472/09-giai-bai-ky-truoc-468/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/photos/header-giai-bai-ky-truoc.webp' | relative_url }}" alt="Chuyên mục Giải bài kỳ trước">
</figure>

### Bài T1/468
*Tìm các số nguyên dương $x, y, z$ sao cho $2^x + 3^y + 5^z = 136$.*

**Lời giải.** Từ $5^z < 136$, suy ra $z \le 3$.

- Với $z = 1$ thì $2^x + 3^y = 131$, suy ra $y \le 4$. Nếu $y = 1$ thì $2^x = 128$ có $x = 7$ thỏa mãn. Nếu $y$ bằng $2, 3, 4$ thì $2^x$ tương ứng bằng $122, 104, 50$ đều không có số mũ $x$ nào thỏa mãn.
- Với $z = 2$ thì $2^x + 3^y = 111$, suy ra $2^x$ chia hết cho $3$ nên không có $x$ nào thỏa mãn.
- Với $z = 3$ thì $2^x + 3^y = 11$, suy ra $y \le 2$. Nếu $y = 1$ thì $2^x = 8$ có $x = 3$ thỏa mãn. Nếu $y = 2$ thì $2^x = 2$ có $x = 1$ thỏa mãn.

Vậy bài toán có ba nghiệm $(x; y; z)$ là $(7; 1; 1)$, $(3; 1; 3)$, $(1; 2; 3)$. $\square$

*Nhận xét.* Nhiều bạn đọc ở Phú Thọ, Vĩnh Phúc, Nghệ An, Quảng Ngãi và TP. Hồ Chí Minh có lời giải đúng. *(VIỆT HẢI)*

---

### Bài T2/468
*Cho $\triangle ABC$ vuông tại $A$, đường cao $AH$. Trên tia đối của tia $AH$ lấy điểm $D$ sao cho $AD = BC$. Trên tia đối của tia $CA$ lấy điểm $E$ sao cho $AB = CE$. Đường vuông góc với $BD$ kẻ từ $A$ cắt $BD$ tại $I$ và cắt $DE$ tại $K$. Tính số đo góc $\widehat{CKE}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-t2-468.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T2/468">
  <figcaption>Hình vẽ Bài T2/468</figcaption>
</figure>

Ta có $\widehat{BAH} = \widehat{BCA}$ (cùng phụ với $\widehat{HAC}$) nên $\widehat{BAD} = \widehat{ECB}$, suy ra $\triangle BAD = \triangle ECB$ (c.g.c), từ đó có $BD = BE$, $\widehat{ABD} = \widehat{CEB}$, $\widehat{ADB} = \widehat{CBE}$ và $\widehat{DBE} = \widehat{ABD} + \widehat{ABE} = \widehat{AEB} + \widehat{ABE} = 90^\circ$.

Do đó tam giác $BDE$ vuông cân tại $B$, $\widehat{BDE} = \widehat{BED} = 45^\circ$. Vì $IK$ vuông góc với $BD$ nên tam giác $IDK$ vuông cân tại $I$, $ID = IK$ và $IK \parallel BE$. Kẻ $CG$ vuông góc với $BE$ tại $G$, ta có $\triangle CGB = \triangle AID$ (cạnh huyền, góc nhọn), suy ra $BG = ID$ hay $BG = KI$, từ đó $\triangle GBK = \triangle IKB$ (c.g.c), suy ra $\widehat{BGK} = \widehat{KIB} = 90^\circ$. Ta có $CG$ và $KG$ cùng vuông góc với $BE$ nên $K, C, G$ thẳng hàng. Vì $KG \parallel DB$ nên $\widehat{GKE} = \widehat{BDE} = 45^\circ$. Vậy $\widehat{CKE} = 45^\circ$. $\square$

*Nhận xét.* Bài toán khá đơn giản, hầu hết các bạn đều có lời giải đúng. Một số bạn kẻ $KG \perp BE$ rồi chứng minh $K, C, G$ thẳng hàng, nhưng có sự ngộ nhận tam giác $BCG$ vuông. *(NGUYỄN XUÂN BÌNH)*

---

### Bài T3/468
*Tìm tất cả các cặp số nguyên tố $(p, q)$ thỏa mãn $p^2 - pq - q^3 = 27$ $(1)$.*

**Lời giải.** *(Theo bạn Lê Hồng Nhung, 8A, THCS Vĩnh Yên, TP. Vĩnh Yên, Vĩnh Phúc).*

Ta có: $(1) \Leftrightarrow p^2 - pq = q^3 + 27 \Leftrightarrow p(p - q) = (q + 3)(q^2 - 3q + 9) > 0$ $(2) \Rightarrow p > q$.

Vì $p$ là số nguyên tố nên $\left[\begin{aligned} q + 3 &\vdots p \\ q^2 - 3q + 9 &\vdots p \end{aligned}\right.$.

- **TH1:** $q + 3 \vdots p \Rightarrow q + 3 \ge p \Rightarrow q^2 - 3q + 9 \le p - q \le q + 3 - q = 3$, điều này vô lý vì $q^2 - 3q + 9 \ge 7$.
- **TH2:** $q^2 - 3q + 9 \vdots p \Rightarrow q^2 - 3q + 9 = kp$ ($k \in \mathbb{N}^*$).
  - Nếu $k = 1$ thì $\begin{cases} q^2 - 3q + 9 = p \\ p - q = q + 3 \end{cases} \Rightarrow q^2 - 5q + 6 = 0 \Rightarrow q = 2, q = 3$.
    - Với $q = 2$ thì $(1) \Leftrightarrow p^2 - 2p - 35 = 0 \Leftrightarrow \left[\begin{aligned} p &= 7 \\ p &= -5 < 0 \text{ (loại)} \end{aligned}\right.$. Cặp $(p = 7, q = 2)$ thỏa mãn $(1)$.
    - Với $q = 3$ thì $(1) \Leftrightarrow p^2 - 3p - 54 = 0 \Leftrightarrow \left[\begin{aligned} p &= 9 \text{ (loại)} \\ p &= -6 \text{ (loại)} \end{aligned}\right.$.
  - Nếu $k \ge 2$ thì dễ thấy $q > 3$. Ta có $p - q = k(q + 3) \Leftrightarrow p = q + qk + 3k \Rightarrow pk = qk + qk^2 + 3k^2 = q^2 - 3q + 9 \Leftrightarrow 3(k^2 - 3) = q(q - 3 - k - k^2)$ $(3)$.
    Do $q$ nguyên tố và $q > 3$ nên $(q, 3) = 1$. Từ $(3)$ suy ra $(k^2 - 3) \vdots q \Rightarrow k^2 - 3 \ge q$ $(4)$. Lại kết hợp với $(3)$ ta có $3 \le q - 3 - k - k^2 \Leftrightarrow q \ge k^2 + k + 6$ $(5)$. Từ $(4)$ và $(5)$ suy ra $k^2 - 3 \ge q \ge k^2 + k + 6$: vô lý.

Vậy cặp số nguyên tố $(p; q)$ cần tìm là $(7; 2)$. $\square$

*Nhận xét.* Một số bạn mắc sai lầm khi từ $p(p-q) = (q+3)(q^2-3q+9)$ với $q > 2$ (cùng chẵn/lẻ) mà suy ngay ra $p = q^2 - 3q + 9$ và $p - q = q + 3$. *(NHƯ HOÀNG)*

---

### Bài T4/468
*Cho hình thoi $ABCD$ có $\widehat{BAD} = 120^\circ$. Các điểm $M, N$ tương ứng di động trên các cạnh $BC$ và $CD$ sao cho $\widehat{MAN} = 30^\circ$. Tìm quỹ tích tâm $O$ của đường tròn ngoại tiếp tam giác $AMN$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-t4-468.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T4/468">
  <figcaption>Hình vẽ Bài T4/468</figcaption>
</figure>

Ta có $\widehat{MON} = 2\widehat{MAN} = 60^\circ \Rightarrow \triangle OMN$ đều. Hơn nữa tứ giác $CMON$ nội tiếp ($\widehat{MON} + \widehat{MCN} = 180^\circ$) nên $\widehat{NCO} = \widehat{NMO} = 60^\circ$, do đó ba điểm $A, O, C$ thẳng hàng.

Gọi $H, K$ lần lượt là trung điểm của $BC$ và $CD$. $E$ và $F$ lần lượt là chân đường phân giác trong đỉnh $A$ của các tam giác $AHC, AKC$. Khi đó $\widehat{HAC} = \widehat{KAC} = \widehat{EAF} = 30^\circ$.

Khi $M \equiv H, N \equiv C$, lúc đó $O$ trùng tâm $I$ của hình thoi $ABCD$. Khi $M \equiv E, N \equiv F$, lúc đó $O$ trùng tâm $P$ của đường tròn ngoại tiếp tam giác $AEF$. Ta sẽ chứng minh quỹ tích $O$ là đoạn $PI$.

Trước hết, ta chứng minh $AP \le AO \le AI$. Giả sử $M$ không trùng $H, E, C$ và $N$ không trùng $K, F, C$. Vì $\widehat{MCN} = 120^\circ < 180^\circ - \widehat{MAN}$ nên $C$ nằm ngoài đường tròn $(O) \Rightarrow OA < OC \Rightarrow AO < AI$. Lại có $\triangle PEF$ đều, $\widehat{EFC} = \widehat{FEC} = \widehat{FPC} = 30^\circ \Rightarrow BC, CD$ tiếp xúc với đường tròn $(AEF)$. Mà đường tròn $(AMN)$ cắt $BC, CD$ nên $AP < AO$. Vậy $O$ thuộc đoạn $PI$.

Ngược lại, giả sử $O$ là một điểm bất kì thuộc đoạn $PI$. Do các đường tròn $(P; PA)$, $(O; OA)$, $(I; IA)$ tiếp xúc nhau tại $A$ nên dễ thấy đường tròn $(O; OA)$ cắt đoạn $BC$ tại hai điểm phân biệt. Gọi một trong hai giao điểm đó là $M$, ta có $\widehat{MOC} < \widehat{MIC} < \widehat{HIC} = 60^\circ$. Gọi $N$ là điểm trên đoạn $CD$ sao cho $\widehat{MON} = 60^\circ$. Suy ra tứ giác $CMON$ nội tiếp, ta có $\widehat{OMN} = \widehat{OCN} = 60^\circ$, $\widehat{ONM} = \widehat{OCM} = 60^\circ$. Do đó $\triangle OMN$ đều, nên $O$ là tâm đường tròn ngoại tiếp $\triangle AMN$.

Vậy quỹ tích điểm $O$ là đoạn thẳng $PI$. $\square$

*Nhận xét.* Không có nhiều bạn tham gia giải bài này và đều cho lời giải chưa thật chặt chẽ; hai bạn có lời giải tốt hơn cả là Đặng Quang Anh (Thanh Hóa) và Đàm Ngọc Hiếu (Phú Yên). *(NGUYỄN THANH HỒNG)*

---

### Bài T5/468
*Giải hệ phương trình:*

$$\begin{cases} (x + y)^2 + \sqrt{3(x + y)} = \sqrt{2(x + y + 1)} + 4 & (1) \\ (x^2 + y - 2)\sqrt{2x + 1} = x^3 + 2y - 5 & (2) \end{cases}$$

**Lời giải.** ĐK: $x + y \ge 0$ và $x \ge -\dfrac{1}{2}$ $(*)$.

Đặt $x + y = u$ ($u \ge 0$), khi đó PT $(1)$ trở thành

$$u^2 + \sqrt{3u} = \sqrt{2(u + 1)} + 4 \Leftrightarrow u^2 - 4 + \sqrt{3u} - \sqrt{2(u + 1)} = 0$$

$$\Leftrightarrow (u - 2)(u + 2) + \frac{3u - 2(u + 1)}{\sqrt{3u} + \sqrt{2(u + 1)}} = 0 \Leftrightarrow (u - 2)\left(u + 2 + \frac{1}{\sqrt{3u} + \sqrt{2(u + 1)}}\right) = 0 \Leftrightarrow u = 2$$

(do $u \ge 0$ nên biểu thức $u + 2 + \dfrac{1}{\sqrt{3u} + \sqrt{2(u + 1)}} > 0$).

Suy ra $y = 2 - x$. Thay vào PT $(2)$ ta thu được

$$(x^2 - x)\sqrt{2x + 1} = x^3 - 2x - 1 \Leftrightarrow x^2\sqrt{2x + 1} + 2x + 1 - x^3 - x\sqrt{2x + 1} = 0$$

$$\Leftrightarrow \sqrt{2x + 1}\left(x^2 + \sqrt{2x + 1}\right) - x\left(x^2 + \sqrt{2x + 1}\right) = 0 \Leftrightarrow \left(x^2 + \sqrt{2x + 1}\right)\left(\sqrt{2x + 1} - x\right) = 0.$$

Với điều kiện $(*)$ thì $x^2 + \sqrt{2x + 1} > 0$, suy ra

$$\sqrt{2x + 1} = x \Leftrightarrow \begin{cases} x \ge 0 \\ x^2 - 2x - 1 = 0 \end{cases} \Leftrightarrow x = 1 + \sqrt{2}.$$

Từ đó $y = 2 - (1 + \sqrt{2}) = 1 - \sqrt{2}$. Nhận thấy $x = 1 + \sqrt{2}$; $y = 1 - \sqrt{2}$ thỏa mãn điều kiện $(*)$. Vậy hệ phương trình có nghiệm duy nhất $(x; y) = (1 + \sqrt{2}; 1 - \sqrt{2})$. $\square$

*Nhận xét.* Nhiều bạn tham gia gửi bài; một số bạn quên điều kiện xác định nên lấy cả $(1 - \sqrt{2}; 1 + \sqrt{2})$. *(PHẠM THỊ BẠCH NGỌC)*

---

### Bài T6/468
*Giải phương trình $-3x^2 + x + 3 + (\sqrt{3x + 2} - 4)\sqrt{3x - 2x^2} + (x - 1)\sqrt{3x + 2} = 0$.*

**Lời giải.** ĐK: $\begin{cases} 3x + 2 \ge 0 \\ 3x - 2x^2 \ge 0 \end{cases} \Leftrightarrow 0 \le x \le \dfrac{3}{2}$.

Phương trình đã cho tương đương với:

$$(3x - 2x^2) - (x^2 + 2x - 3) + (\sqrt{3x + 2} - x - 3)\sqrt{3x - 2x^2} + (x - 1)\sqrt{3x - 2x^2} + (x - 1)\sqrt{3x + 2} = 0$$

$$\Leftrightarrow \sqrt{3x - 2x^2}\left(\sqrt{3x - 2x^2} + \sqrt{3x + 2} - x - 3\right) + (x - 1)\left(\sqrt{3x - 2x^2} + \sqrt{3x + 2} - x - 3\right) = 0$$

$$\Leftrightarrow \left(\sqrt{3x - 2x^2} + x - 1\right)\left(\sqrt{3x - 2x^2} + \sqrt{3x + 2} - x - 3\right) = 0$$

$$\Leftrightarrow \left[ \begin{aligned} \sqrt{3x - 2x^2} &= 1 - x & (1) \\ \sqrt{3x - 2x^2} + \sqrt{3x + 2} &= x + 3 & (2) \end{aligned} \right.$$

Ta có $(1) \Leftrightarrow \begin{cases} x \le 1 \\ 3x^2 - 5x + 1 = 0 \end{cases} \Leftrightarrow x = \dfrac{5 - \sqrt{13}}{6}$ (thỏa mãn điều kiện bài toán).

Xét phương trình $(2)$. Áp dụng bất đẳng thức Cauchy cho hai số không âm, ta có $\sqrt{3x - 2x^2} \le \dfrac{1 + (3x - 2x^2)}{2}$; $\sqrt{3x + 2} \le \dfrac{1 + (3x + 2)}{2}$, đẳng thức không xảy ra khi $x \ge 0$. Do đó:

$$\sqrt{3x - 2x^2} + \sqrt{3x + 2} < -x^2 + 3x + 2 \quad (3).$$

Từ $(2), (3)$ suy ra $x + 3 < -x^2 + 3x + 2 \Rightarrow (x - 1)^2 < 0$ (vô lí). Phương trình $(2)$ vô nghiệm.

Vậy phương trình trong đầu bài có nghiệm duy nhất $x = \dfrac{5 - \sqrt{13}}{6}$. $\square$

*Nhận xét.* Có thể đặt $t = \sqrt{3x - 2x^2} \ge 0$ để được phương trình bậc hai đối với $t$ và quy về hai trường hợp như trên. *(NGUYỄN ANH DŨNG)*

---

### Bài T7/468
*Cho tam giác $ABC$ có ba góc nhọn. Chứng minh rằng $\tan^2 A + \tan^2 B + \tan^2 C > 4(\cot^2 A + \cot^2 B + \cot^2 C)$.*

**Lời giải.** *(Của bạn Dương Hồng Sơn, 11A9, THPT Dương Quảng Hàm, Văn Giang, Hưng Yên).*

Đặt $\tan A = x$, $\tan B = y$, $\tan C = z$. Do $A, B, C$ là các góc nhọn nên $x, y, z > 0$. Vì $A, B, C$ là ba góc của tam giác nên ta có hệ thức quen biết $\tan A + \tan B + \tan C = \tan A \tan B \tan C$, tức là $x + y + z = xyz$ $(*)$.

Bất đẳng thức cần chứng minh tương đương với

$$x^2 + y^2 + z^2 > 4\left(\frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2}\right) \Leftrightarrow x^2 y^2 z^2 (x^2 + y^2 + z^2) > 4(x^2 y^2 + y^2 z^2 + z^2 x^2)$$

$$\Leftrightarrow (x + y + z)^2 (x^2 + y^2 + z^2) > 4(x^2 y^2 + y^2 z^2 + z^2 x^2) \quad (\text{do } (*))$$

$$\Leftrightarrow (x^2 + y^2 + z^2)^2 + 2(xy + yz + xz)(x^2 + y^2 + z^2) > 4(x^2 y^2 + y^2 z^2 + z^2 x^2) \quad (1).$$

Ta có $(x^2 - y^2)^2 + (y^2 - z^2)^2 + (z^2 - x^2)^2 \ge 0 \Rightarrow (x^2 + y^2 + z^2)^2 \ge 3(x^2 y^2 + y^2 z^2 + x^2 z^2)$ $(2)$, và $2(xy + yz + xz)(x^2 + y^2 + z^2) \ge 2(xy + yz + xz)^2 > x^2 y^2 + y^2 z^2 + x^2 z^2$ $(3)$.

Cộng $(2)$ và $(3)$ theo vế ta suy ra $(1)$. $\square$

*Nhận xét.* Bài toán bất đẳng thức trên thuộc dạng cơ bản; nhiều bạn có lời giải tốt không cần dùng đạo hàm. *(ĐẶNG HÙNG THẮNG)*

---

### Bài T8/468
*Cho tứ diện $ABCD$ nội tiếp mặt cầu tâm $O$, bán kính $R = 1$ và $O$ nằm trong tứ diện. Chứng minh rằng tồn tại một mặt của tứ diện có chu vi lớn hơn $2\sqrt{3}$.*

**Lời giải.** Ta cần có bốn bổ đề.

- **Bổ đề 1.** Với mọi tam giác $ABC$, ta có $(BC + CA + AB)^2 > 2(BC^2 + CA^2 + AB^2)$.
- **Bổ đề 2.** Nếu điểm $M$ nằm trong tứ diện $ABCD$ và $V_A, V_B, V_C, V_D$ theo thứ tự là thể tích của các tứ diện $MBCD, MCDA, MDAB, MABC$ thì $V_A \overrightarrow{MA} + V_B \overrightarrow{MB} + V_C \overrightarrow{MC} + V_D \overrightarrow{MD} = \vec{0}$.
  *(Bổ đề 1 và bổ đề 2 rất quen thuộc, không trình bày phép chứng minh ở đây.)*
- **Bổ đề 3.** Nếu tứ diện $ABCD$ nội tiếp mặt cầu tâm $O$, bán kính bằng $1$ và $O$ nằm trong tứ diện thì $|\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}| < 2$.
  *Chứng minh.* Gọi $V, V_A, V_B, V_C, V_D$ theo thứ tự là thể tích các tứ diện $ABCD, OBCD, OCDA, ODAB, OABC$. Theo bổ đề 2: $V_A \overrightarrow{OA} + V_B \overrightarrow{OB} + V_C \overrightarrow{OC} + V_D \overrightarrow{OD} = \vec{0}$. Vì $\overrightarrow{OB}, \overrightarrow{OC}, \overrightarrow{OD}$ đôi một không cùng phương và $OA = OB = OC = OD = 1$ nên
  $$2V_A = V_A + |-V_A \overrightarrow{OA}| = V_A + |V_B \overrightarrow{OB} + V_C \overrightarrow{OC} + V_D \overrightarrow{OD}| < V_A + |V_B \overrightarrow{OB}| + |V_C \overrightarrow{OC}| + |V_D \overrightarrow{OD}| = V_A + V_B + V_C + V_D = V.$$
  Do đó $V - 2V_A > 0$. Tương tự $V - 2V_B > 0$, $V - 2V_C > 0$, $V - 2V_D > 0$. Vậy theo bổ đề 2:
  $$V|\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}| = |(V - 2V_A)\overrightarrow{OA} + (V - 2V_B)\overrightarrow{OB} + (V - 2V_C)\overrightarrow{OC} + (V - 2V_D)\overrightarrow{OD}|$$
  $$< (V - 2V_A) + (V - 2V_B) + (V - 2V_C) + (V - 2V_D) = 4V - 2V = 2V.$$
  Điều đó có nghĩa là $|\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD}| < 2$.
- **Bổ đề 4.** Nếu tứ diện $ABCD$ nội tiếp mặt cầu tâm $O$, bán kính bằng $1$ và $O$ nằm trong tứ diện thì $AB^2 + CD^2 + AC^2 + DB^2 + AD^2 + BC^2 > 12$.
  *Chứng minh.* Chú ý rằng $OA = OB = OC = OD = 1$, theo bổ đề 3, ta có
  $$AB^2 + CD^2 + AC^2 + DB^2 + AD^2 + BC^2 = (\overrightarrow{OA} - \overrightarrow{OB})^2 + (\overrightarrow{OC} - \overrightarrow{OD})^2 + (\overrightarrow{OA} - \overrightarrow{OC})^2 + (\overrightarrow{OD} - \overrightarrow{OB})^2 + (\overrightarrow{OA} - \overrightarrow{OD})^2 + (\overrightarrow{OB} - \overrightarrow{OC})^2$$
  $$= 12 + 4 - (\overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD})^2 > 12 + 4 - 4 = 12.$$

*Trở lại giải bài toán T8/468.* Nếu chu vi các mặt của tứ diện $ABCD$ không lớn hơn $2\sqrt{3}$ thì theo bổ đề 1:

$$12 = (2\sqrt{3})^2 \ge (BC + CD + DB)^2 > 2(BC^2 + CD^2 + DB^2);$$

tương tự cho ba mặt còn lại. Cộng bốn bất đẳng thức đó lại ta được $4 \cdot 12 > 4(AB^2 + CD^2 + AC^2 + DB^2 + AD^2 + BC^2)$, suy ra $12 > AB^2 + CD^2 + AC^2 + DB^2 + AD^2 + BC^2 > 12$ (mâu thuẫn với bổ đề 4). Điều đó có nghĩa là tồn tại một mặt của tứ diện $ABCD$ có chu vi lớn hơn $2\sqrt{3}$. $\square$

*Nhận xét.* Bài toán này khó, không bạn nào tham gia giải. *(NGUYỄN MINH HÀ)*

---

### Bài T9/468
*Tìm giá trị nhỏ nhất, giá trị lớn nhất của biểu thức $A = \dfrac{x^4 + y^4 + 2xy + 9}{x^4 + y^4 + 3}$, $\forall x, y \in \mathbb{R}$.*

**Lời giải.** Ta có $A = \dfrac{x^4 + y^4 + 2xy + 9}{x^4 + y^4 + 3} = 1 + 2B$, trong đó $B = \dfrac{xy + 3}{x^4 + y^4 + 3}$.

*Nhận xét.* Nếu $t \in \mathbb{R}$, $p = \dfrac{t + 3}{2t^2 + 3}$ thì $2pt^2 + 3p = t + 3 \Rightarrow 2pt^2 - t + 3(p - 1) = 0 \Rightarrow \Delta = 1 - 24p(p - 1) \ge 0 \Rightarrow \dfrac{6 - \sqrt{42}}{12} \le p \le \dfrac{6 + \sqrt{42}}{12}$.

Kí hiệu $p = xy$, dùng bất đẳng thức Cauchy cho hai số ta có:

- $\dfrac{6 + \sqrt{42}}{6}(x^4 + y^4 + 3) - 2(xy + 3) \ge \dfrac{6 + \sqrt{42}}{6}(2p^2 + 3) - 2(p + 3) = \dfrac{6 + \sqrt{42}}{3}p^2 - 2p + \dfrac{\sqrt{42} - 6}{2} \ge 0$, do $\dfrac{6 + \sqrt{42}}{3} \cdot \dfrac{\sqrt{42} - 6}{2} = \dfrac{42 - 36}{6} = 1$.
- $2(xy + 3) - \dfrac{6 - \sqrt{42}}{6}(x^4 + y^4 + 3) = \dfrac{\sqrt{42} - 6}{6}(x^4 + y^4 + 3) + 2xy + 6 \ge \dfrac{\sqrt{42} - 6}{6}(2p^2 + 3) + 2p + 6 = \dfrac{\sqrt{42} - 6}{3}p^2 + 2p + \dfrac{\sqrt{42} + 6}{2} \ge 0$.

Do đó:

- $A \le 1 + \dfrac{6 + \sqrt{42}}{6} = \dfrac{12 + \sqrt{42}}{6}$, đẳng thức xảy ra khi và chỉ khi $x = y = \pm\sqrt{\dfrac{\sqrt{42} - 6}{2}}$.
- $A \ge 1 + \dfrac{6 - \sqrt{42}}{6} = \dfrac{12 - \sqrt{42}}{6}$, đẳng thức xảy ra khi và chỉ khi $x = -y = \pm\sqrt{\dfrac{\sqrt{42} + 6}{2}}$.

Vậy giá trị lớn nhất của $A$ bằng $\dfrac{12 + \sqrt{42}}{6}$, giá trị nhỏ nhất của $A$ bằng $\dfrac{12 - \sqrt{42}}{6}$. $\square$

*Nhận xét.* Bài toán bất đẳng thức trên thuộc dạng cơ bản; nhiều bạn có lời giải tốt không cần dùng đạo hàm. *(NGUYỄN MINH ĐỨC)*

---

### Bài T10/468
*Một người thợ luôn phải làm việc lát những căn phòng có kích thước $2^n \times 2^n$ ô vuông bằng các mảnh đá lát hình đô-mi-nô kích thước $1 \times 3$ ô vuông và các mảnh đá lát hình thước thợ kích thước $3$ ô vuông. Anh ta phải lát kín căn phòng, chỉ trừ lại duy nhất $1$ ô vuông để trống không lát đá để trang trí đặc biệt. Do giá thành một viên đá lát hình thước thợ đắt hơn nhiều giá thành một viên đá lát hình đô-mi-nô, cho nên anh ta muốn sử dụng càng ít viên đá hình thước thợ càng tốt. Anh ta nhận thấy rằng dù vị trí ô vuông đặc biệt ở đâu chăng nữa, chưa lần nào anh ta phải dùng nhiều hơn $n$ mảnh đá lát hình thước thợ để hoàn thành công việc của mình. Hãy chứng minh rằng khẳng định của người thợ luôn đúng với mọi số nguyên dương $n$.*

**Lời giải.** Trước khi chứng minh bài toán, ta chứng minh một số bổ đề.

- **Bổ đề 1.** Mọi hình chữ nhật có kích thước một cạnh chia hết cho $3$ lát được bởi các viên đá hình đô-mi-nô $1 \times 3$ ô vuông. *(Hiển nhiên.)*
- **Bổ đề 2.** Mọi hình thước thợ tạo bởi $3$ hình vuông kích thước $2^n \times 2^n$ đều lát được bởi một số viên đá hình đô-mi-nô và $1$ viên đá hình thước thợ.
  *Chứng minh.* Hiển nhiên kết luận đúng cho $n = 1$. Giả sử kết luận đúng cho $n = k - 1$ thì ta chia một hình thước thợ tạo bởi $3$ hình vuông kích thước $2^k \times 2^k$ thành các hình chữ nhật có một cạnh chia hết cho $3$ và một thước thợ tạo bởi $3$ hình vuông kích thước $2^{k-1} \times 2^{k-1}$ như trong (h.1). Dễ nhận thấy các hình chữ nhật thu được đều có độ dài một cạnh chia hết cho $3$, cho nên chúng lát được bởi các viên đá đô-mi-nô theo Bổ đề 1. Hình thước thợ gồm $3$ ô vuông kích thước $2^{k-1} \times 2^{k-1}$ còn lại thì theo giả thiết quy nạp lát được bởi các viên đá đô-mi-nô và $1$ viên đá hình thước thợ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-t10-468-h1.svg' | relative_url }}" alt="Hình 1 — Bài T10/468">
  <figcaption>Hình 1</figcaption>
</figure>

Bây giờ ta chứng minh kết luận của bài toán. Rõ ràng kết luận của người thợ hiển nhiên đúng trong trường hợp $n = 1$. Giả sử kết luận đã đúng cho $n = k - 1 \ge 1$. Xét một căn phòng hình vuông kích thước $2^k \times 2^k$ ô vuông. Chia hình vuông này thành $4$ hình vuông bằng nhau, thì ô vuông trống phải rơi vào một trong $4$ phần này, chẳng hạn vào góc phần tư thứ nhất (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-t10-468-h2.svg' | relative_url }}" alt="Hình 2 — Bài T10/468">
  <figcaption>Hình 2</figcaption>
</figure>

Theo giả thiết quy nạp thì cần không quá $k - 1$ thước thợ để lát hình vuông ở góc phần tư thứ nhất, và để lát hình thước thợ gồm $3$ hình vuông kích thước $2^{k-1} \times 2^{k-1}$ thì theo Bổ đề 2 ta cần $1$ viên đá hình thước thợ. Tóm lại, số đá hình thước thợ cần dùng để lát căn phòng hình vuông kích thước $2^k \times 2^k$ ô vuông không quá $(k - 1) + 1 = k$ viên đá hình thước thợ. Kết luận bài toán được chứng minh. $\square$

*Nhận xét.* Nhiều bạn đọc ở Hà Nội, Nghệ An, Vĩnh Phúc, Thái Bình, Vĩnh Long, Phú Yên, Nam Định, Quảng Bình và Thừa Thiên Huế có lời giải tốt. *(VŨ ĐÌNH HÒA)*

---

### Bài T11/468
*Cho $a, b, c$ là ba cạnh của một tam giác có diện tích $S$ và $x, y, z$ là ba số dương. Chứng minh rằng:*

1. $xa^2 + yb^2 + zc^2 \ge 4\sqrt{xy + yz + zx}\,S$ $(1)$.
2. $2\left[(y + z)bc + (z + x)ca + (x + y)ab\right] - (y+z)a^2 - (z+x)b^2 - (x+y)c^2 \ge \dots$ — cụ thể ở bản in: $(y + z)bc + (z + x)ca + (x + y)ab - xa^2 - yb^2 - zc^2 \dots$ (trong lời giải dùng dạng $(y+z)\dfrac{a^2 - (b-c)^2}{4S} + (z+x)\dfrac{b^2 - (c-a)^2}{4S} + (x+y)\dfrac{c^2 - (a-b)^2}{4S} \ge 2\sqrt{xy+yz+zx}$ tương đương $2[(y+z)bc + (z+x)ca + (x+y)ab] - \cdots$, cụ thể bản in ghi $(y+z)bc + (z+x)ca + (x+y)ab - xa^2 - yb^2 - zc^2$ với hệ số $2$ ở đầu vế trái: $2(y+z)bc + (z+x)ca + (x+y)ab - xa^2 - yb^2 - zc^2 \ge 4\sqrt{xy+yz+zx}\,S$ $(2)$).

**Lời giải.** Ta có bổ đề: Cho $m, n, p$ là ba số thực thỏa mãn $m + n + p > 0$, $mn + np + pm > 0$; $x, y, z$ là ba số dương. Khi đó:

$$(y + z)m + (z + x)n + (x + y)p \ge 2\sqrt{(xy + yz + zx)(mn + np + pm)} \quad (3).$$

*Chứng minh.* Đặt $u = \sqrt{2(xy + yz + zx)}$, $v = \sqrt{2(mn + np + pm)}$. Khi đó $u > 0, v > 0$ và $u^2 + x^2 + y^2 + z^2 = (x + y + z)^2$, $v^2 + m^2 + n^2 + p^2 = (m + n + p)^2$.

$$(3) \Leftrightarrow (x + y + z)(m + n + p) - mx - ny - zp \ge uv \Leftrightarrow \sqrt{(u^2 + x^2 + y^2 + z^2)(v^2 + m^2 + n^2 + p^2)} \ge uv + mx + ny + zp.$$

Đây chính là BĐT Bunyacovsky. Dấu "$=$" xảy ra $\Leftrightarrow \begin{cases} m, n, p > 0 \\ \dfrac{m}{x} = \dfrac{n}{y} = \dfrac{p}{z} \end{cases}$.

Bây giờ ta áp dụng bổ đề để giải bài toán:

1) Gọi $A, B, C$ là $3$ góc của tam giác ứng với các cạnh $a, b, c$. Dễ thấy khi cho $m = \cot A = \dfrac{b^2 + c^2 - a^2}{4S}$, $n = \cot B = \dfrac{c^2 + a^2 - b^2}{4S}$, $p = \cot C = \dfrac{a^2 + b^2 - c^2}{4S}$ thì chúng thỏa mãn điều kiện ở bổ đề (do $\cot A \cot B + \cot B \cot C + \cot C \cot A = 1$). Do đó:

$$(y + z)\frac{b^2 + c^2 - a^2}{4S} + (z + x)\frac{c^2 + a^2 - b^2}{4S} + (x + y)\frac{a^2 + b^2 - c^2}{4S} \ge 2\sqrt{xy + yz + zx}$$

$$\Leftrightarrow xa^2 + yb^2 + zc^2 \ge 4\sqrt{xy + yz + zx}\,S.$$

Dấu "$=$" xảy ra khi $\dfrac{\cot A}{x} = \dfrac{\cot B}{y} = \dfrac{\cot C}{z} \Leftrightarrow \dfrac{b^2 + c^2 - a^2}{x} = \dfrac{c^2 + a^2 - b^2}{y} = \dfrac{a^2 + b^2 - c^2}{z}$.

2) Tương tự, cho $m = \tan \dfrac{A}{2} = \dfrac{(a + b - c)(a + c - b)}{4S}$, $n = \tan \dfrac{B}{2} = \dfrac{(b + c - a)(b + a - c)}{4S}$, $p = \tan \dfrac{C}{2} = \dfrac{(c + a - b)(c + b - a)}{4S}$, ta có (vì $\tan\dfrac{A}{2}\tan\dfrac{B}{2} + \tan\dfrac{B}{2}\tan\dfrac{C}{2} + \tan\dfrac{C}{2}\tan\dfrac{A}{2} = 1$):

$$(y + z)\frac{a^2 - (b - c)^2}{4S} + (z + x)\frac{b^2 - (c - a)^2}{4S} + (x + y)\frac{c^2 - (a - b)^2}{4S} \ge 2\sqrt{xy + yz + zx}.$$

Từ đó suy ra bất đẳng thức $(2)$. Dấu "$=$" xảy ra khi $\dfrac{\tan(A/2)}{x} = \dfrac{\tan(B/2)}{y} = \dfrac{\tan(C/2)}{z}$. $\square$

*Nhận xét.* Không nhiều bạn tham gia giải bài này; lời giải ý 2 của một số bạn còn dài. *(TRẦN HỮU NAM)*

---

### Bài T12/468
*Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(I)$. Tia $AB$ giao tia $CD$ tại $E$, tia $DA$ giao tia $CB$ tại $F$. Gọi $(I_1), (I_2)$ lần lượt là đường tròn nội tiếp các tam giác $EFB, EFD$. Chứng minh rằng $\widehat{I_1IB} = \widehat{I_2ID}$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-t12-468.svg' | relative_url }}" alt="Hình vẽ lời giải Bài T12/468">
  <figcaption>Hình vẽ Bài T12/468</figcaption>
</figure>

Giả sử $M, N, S, T$ lần lượt là tiếp điểm của đường tròn $(I)$ với $AD, CD, BC, AB$. Gọi $P$ là tiếp điểm của đường tròn $(I_1)$ với $EB$; $Q$ là tiếp điểm của $(I_2)$ với $DF$. Ta có $\widehat{IBI_1} = \widehat{IDI_2} = 90^\circ$.

Xét $\triangle ITB$ và $\triangle BPI_1$ có $\widehat{ITB} = \widehat{I_1PB} = 90^\circ$; $\widehat{I_1BP} = \widehat{BIT}$ (cùng phụ với $\widehat{TBI}$) $\Rightarrow \triangle ITB \sim \triangle BPI_1$ (g.g) $\Rightarrow \dfrac{IB}{BI_1} = \dfrac{IT}{BP}$ $(1)$.

Tương tự $\triangle IMD \sim \triangle DQI_2 \Rightarrow \dfrac{ID}{DI_2} = \dfrac{IM}{DQ}$ $(2)$.

Mặt khác ta có $BP = \dfrac{BE + BF - EF}{2}$; $DQ = \dfrac{DE + DF - EF}{2}$. Sử dụng tính chất tứ giác ngoại tiếp đường tròn ta thấy

$$BE + BF = TE - TB + BF = EN - BS + BF = EN + FS = DE - DN + FM = DE - DN + DF + DM = DE + DF.$$

Từ đó suy ra $BP = DQ$, mà $IT = IM$, từ đây kết hợp với $(1)$ và $(2)$ ta thu được $\dfrac{IB}{BI_1} = \dfrac{ID}{DI_2}$. Do đó $\triangle IBI_1 \sim \triangle IDI_2$ (c.g.c) $\Rightarrow \widehat{I_1IB} = \widehat{I_2ID}$ (đpcm). $\square$

*Nhận xét.* Tất cả các lời giải gửi về Tòa soạn đều đúng và trình bày tương tự cách giải trên. *(HỒ QUANG VINH)*

---

### Bài L1/468
*Có bốn êlectron đứng yên ở bốn đỉnh của một tứ diện đều cạnh $a$. Xác định vận tốc cực đại của các êlectron khi chúng được tự do. Coi các êlectron chuyển động chỉ do tương tác tĩnh điện.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-l1-468.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L1/468">
  <figcaption>Hình vẽ Bài L1/468</figcaption>
</figure>

Có thể lập luận: năng lượng của hệ bốn êlectron ($W_{\text{hệ}}$) ở bốn đỉnh của tứ diện đều cạnh $a$ bằng năng lượng tạo thành hệ đó.

- Khi đưa êlectron thứ nhất tới đỉnh $A$: $W = 0$; $V_B = V_C = V_D = -k\dfrac{e}{a}$.
- Khi đưa thêm êlectron thứ hai tới đỉnh $B$: $W_1 = k\dfrac{e^2}{a}$; $V_C = V_D = -2k\dfrac{e}{a}$.
- Khi đưa thêm êlectron thứ ba tới đỉnh $C$ và êlectron cuối cùng tới đỉnh $D$: $\Delta W_1 = 2k\dfrac{e^2}{a}$, $V_D = -3k\dfrac{e}{a} \Rightarrow \Delta W_2 = 3k\dfrac{e^2}{a}$.

Năng lượng hệ: $W = W_1 + \Delta W_1 + \Delta W_2 = 6k\dfrac{e^2}{a}$.

Khi hệ được tự do: $W' = 4 \cdot \dfrac{1}{2}mv^2 + W_t$, với $W_t \ge 0$. Theo định luật bảo toàn năng lượng:

$$W' = W \Leftrightarrow 4 \cdot \frac{1}{2}mv^2 + W_t = 6k\frac{e^2}{a} \Rightarrow v_{\max} = e\sqrt{\frac{3k}{ma}}. \quad \square$$

*Nhận xét.* Rất tiếc là không có bạn nào có lời giải đúng bài này. *(ĐINH THỊ THÁI QUỲNH)*

---

### Bài L2/468
*Một con lắc lò xo thẳng đứng (lò xo $k = 20\text{ N/m}$) treo vật nhỏ $A$ ($m_A = 100\text{ gam}$); dưới $A$ là vật nhỏ $B$ ($m_B = 100\text{ gam}$) được nối với $A$ bằng một sợi dây mềm $A_0B_0$ đủ dài. Kéo $B$ từ vị trí cân bằng $B_0$ của $B$ xuống tới $B_1$ với $B_0B_1 = 20\text{ cm}$ rồi thả nhẹ $B$ ra thì $B$ sẽ đi từ $B_0$ lên tới vị trí cao nhất là $D$. Nếu tại $D$ dây nối bị tuột nên $B$ bị rơi xuống. Tính thời gian để vật $B$ rơi từ $D$ tới $B_1$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/472/figures/gbkt-l2-468.svg' | relative_url }}" alt="Hình vẽ lời giải Bài L2/468">
  <figcaption>Hình vẽ Bài L2/468</figcaption>
</figure>

Phương trình định luật II Newton: $mg - T = ma = -m\omega^2 x$.

Tại vị trí $C$ dây bị chùng thì: $T = 0 \Rightarrow x = \dfrac{-g}{\omega^2} = \dfrac{-2mg}{k} = -10\text{ cm}$.

Vận tốc của vật $B$ lúc ấy: $v = -\omega\sqrt{A^2 - x^2} = -\sqrt{3}\text{ m/s}$.

Tại $D$ vận tốc của vật $B$ bằng $0$, sau đó vật $B$ rơi tự do. Khoảng cách $CD$ bằng: $CD = \dfrac{v^2}{2g} = 15\text{ (cm)}$.

Khoảng cách $DB_1$ bằng: $DB_1 = DC + CB_0 + B_0B_1 = 45\text{ (cm)}$.

Thời gian vật $B$ rơi từ $D$ đến $B_1$ là:

$$t_{DB_1} = \sqrt{\frac{2DB_1}{g}} = 0{,}3\text{ s}. \quad \square$$

*Nhận xét.* Hai bạn có lời giải đúng là Nguyễn Bình Yên (Long An) và Nguyễn Minh Long (Vĩnh Long). *(NGUYỄN XUÂN QUANG)*
