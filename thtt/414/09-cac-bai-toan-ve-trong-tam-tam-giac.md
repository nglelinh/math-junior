---
layout: thtt_article
title: "Các bài toán về trọng tâm tam giác"
slug: "09-cac-bai-toan-ve-trong-tam-tam-giac"
section: "Bạn đọc tìm tòi"
author: "Hoàng Ngọc Cảnh (GV THPT chuyên Hà Tĩnh)"
issue: 414
month: "12"
year: 2011
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/414/09-cac-bai-toan-ve-trong-tam-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Khái niệm vectơ được đưa vào đầu chương trình hình học THPT đã trang bị cho học sinh một phương tiện rất hữu hiệu trong việc giải các bài toán hình học. Sau đây ta nghiên cứu một vấn đề quen thuộc: *trọng tâm của tam giác*, bằng phương pháp vectơ trong phạm vi kiến thức phổ thông.

Xét tam giác $ABC$ có trọng tâm $G$, $M$ là điểm bất kì. Các đẳng thức vectơ thường dùng:

$$\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0} \tag{*}$$

$$\overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG}. \tag{**}$$

Hai tam giác $ABC$ và $A'B'C'$ có cùng trọng tâm khi và chỉ khi một trong ba hệ thức sau được thỏa mãn:

$$\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0} \tag{1}$$

$$\overrightarrow{AB'} + \overrightarrow{BC'} + \overrightarrow{CA'} = \vec{0} \tag{2}$$

$$\overrightarrow{AC'} + \overrightarrow{BA'} + \overrightarrow{CB'} = \vec{0}. \tag{3}$$

**Nhận xét.** *Cho tam giác $ABC$, các điểm $A', B', C'$ lần lượt thuộc các đường thẳng $BC, CA, AB$ thỏa mãn $AA', BB', CC'$ đồng quy và $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$ thì $AA', BB', CC'$ là các trung tuyến của tam giác $ABC$.*

Thật vậy, từ (3) suy ra $\dfrac{\overline{BA'}}{\overline{BC}} = \dfrac{\overline{CB'}}{\overline{CA}} = \dfrac{\overline{AC'}}{\overline{AB}} \quad (4)$. Theo định lí Ceva ta có $\dfrac{\overline{A'B}}{\overline{A'C}}\cdot\dfrac{\overline{B'C}}{\overline{B'A}}\cdot\dfrac{\overline{C'A}}{\overline{C'B}} = -1 \quad (5)$. Từ (4) và (5) suy ra nhận xét trên.

---

**Bài toán 1.** *Cho tam giác $ABC$, gọi $A', B', C'$ lần lượt là chân các đường cao hạ từ $A, B, C$. Chứng minh rằng tam giác $ABC$ là đều khi một trong ba đẳng thức (1), (2), (3) được thỏa mãn.*

**Lời giải.** Từ nhận xét và giả thiết, các đường $AA', BB', CC'$ vừa là đường cao vừa là trung tuyến, vậy tam giác $ABC$ là tam giác đều (đpcm). $\blacksquare$

*(Kết quả vẫn đúng khi thay chân đường cao bởi chân đường phân giác trong của các góc $A, B, C$.)*

---

**Bài toán 2.** *Cho tam giác $ABC$ ngoại tiếp đường tròn $(O)$. Gọi $A', B', C'$ lần lượt là các tiếp điểm thuộc các cạnh $BC, CA, AB$. Biết $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$. Chứng minh rằng tam giác $ABC$ đều.*

*Hướng dẫn.* Chứng minh các đường thẳng $AA', BB', CC'$ đồng quy (theo định lí Ceva) rồi áp dụng Nhận xét.

---

**Bài toán 3.** *Cho tam giác $ABC$ kẻ các đường cao $AA_1, BB_1, CC_1$. Trên các tia $AA_1, BB_1, CC_1$ lấy lần lượt các điểm $A', B', C'$ sao cho $AA_1\cdot AA' = BB_1\cdot BB' = CC_1\cdot CC'$. Chứng minh hai tam giác $ABC$ và $A'B'C'$ có cùng trọng tâm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/09-hinh-1.svg' | relative_url }}" alt="Hình 1 — Bài toán 3">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** *(h. 1).* Gọi $S$ là diện tích tam giác $ABC$, ta có $2S = AA_1\cdot BC = BB_1\cdot CA = CC_1\cdot AB$. Từ giả thiết có

$$\frac{AA'}{BC} = \frac{BB'}{AC} = \frac{CC'}{AB}. \tag{6}$$

Lấy điểm $M$ dựng $\overrightarrow{NM} = \overrightarrow{AA'}$. Qua $N, M$ kẻ các đường thẳng lần lượt song song với $CC', BB'$, chúng cắt nhau tại $P$. Ta chứng minh được $\triangle MNP \sim \triangle CBA$. Từ (6) suy ra $\overrightarrow{MP} = \overrightarrow{BB'}, \; \overrightarrow{PN} = \overrightarrow{CC'}$. Do đó $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$ (đpcm). $\blacksquare$

---

**Bài toán 4.** *Cho tam giác $ABC$, dựng trên các cạnh tam giác ra miền ngoài tam giác các tam giác cân đồng dạng với nhau: $BCA', ACB', ABC'$ (cân tại các đỉnh $A', B', C'$). Chứng minh rằng $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/09-hinh-2.svg' | relative_url }}" alt="Hình 2 — Bài toán 4">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** *(h. 2).* Gọi $A_1$ là điểm đối xứng với $A'$ qua trung điểm $O$ của cạnh $BC$ (nên $A_1BA'C$ là hình bình hành). Ta chứng minh được $\triangle C'BA_1$ và $\triangle B'A_1C$ bằng nhau, suy ra tứ giác $AB'A_1C'$ là hình bình hành. Gọi $O, I$ lần lượt là giao điểm hai đường chéo của hai hình bình hành $A_1BA'C$ và $AB'A_1C'$. Ta thấy $AO, A'I$ là trung tuyến của tam giác $AA'A_1$ lại là trung tuyến riêng của các tam giác $ABC, A'B'C'$. $AO$ cắt $A'I$ tại $G$ thì $G$ là trọng tâm chung của hai tam giác $ABC$ và $A'B'C'$. Vậy $\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$ (đpcm). $\blacksquare$

---

**Bài toán 5.**
a) *Cho tam giác $ABC$, xác định điểm $I$ thuộc miền tam giác $ABC$ sao cho $I$ là trọng tâm của tam giác tạo bởi chân ba đường vuông góc hạ từ $I$ xuống ba cạnh tam giác $ABC$.*
b) *Gọi chu vi tam giác $ABC$ là $2p$. Tổng các khoảng cách từ $I$ xuống ba cạnh tam giác $ABC$ là $h$. Chứng minh rằng $p \ge \sqrt{3}\,h$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/09-hinh-3.svg' | relative_url }}" alt="Hình 3 — Bài toán 5">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** *(h. 3).*

a) Gọi $H, K, L$ là chân các đường vuông góc hạ từ $I$ xuống các cạnh tam giác. Ta có $\overrightarrow{IH} + \overrightarrow{IK} + \overrightarrow{IL} = \vec{0}$. Dựng tam giác $PQR$ sao cho $\overrightarrow{PQ} = \overrightarrow{IH}, \; \overrightarrow{QR} = \overrightarrow{IK}, \; \overrightarrow{RP} = \overrightarrow{IL}$. Ta thấy $\triangle PQR \sim \triangle BCA$. Đặt $BC = a, AC = b, AB = c$, $IH = x, IK = y, IL = z$, ta có $x : y : z = a : b : c$. Suy ra $I$ là giao điểm các đường đối trung (điểm Lemoine) của tam giác $ABC$.

b) Đặt $\dfrac{h}{2p} = k$ thì $x = ka, y = kb, z = kc$. Gọi $S$ là diện tích tam giác $ABC$. Ta có $2S = xa + yb + zc = k(a^2 + b^2 + c^2) \Rightarrow k = \dfrac{2S}{a^2 + b^2 + c^2}$. Ta cần chứng minh $a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S$ (bất đẳng thức Weitzenböck quen thuộc, bạn đọc tự chứng minh). $\blacksquare$

---

**Bài toán 6.** *(IMO 2005) Trên các cạnh của tam giác đều $ABC$ chọn sáu điểm $A_1, A_2$ trên $BC$; $B_1, B_2$ trên $AC$; $C_1, C_2$ trên $AB$. Các điểm này là đỉnh của một lục giác lồi $A_1A_2B_1B_2C_1C_2 \; (H)$ có sáu cạnh bằng nhau. Chứng minh rằng các đường thẳng $A_1B_2, B_1C_2, C_1A_2$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/09-hinh-4.svg' | relative_url }}" alt="Hình 4 — Bài toán 6 (IMO 2005)">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** *(h. 4).* Ta có $\overrightarrow{A_1A_2} + \overrightarrow{A_2B_1} + \overrightarrow{B_1B_2} + \overrightarrow{B_2C_1} + \overrightarrow{C_1C_2} + \overrightarrow{C_2A_1} = \vec{0}$. Mà $\overrightarrow{A_1A_2} + \overrightarrow{B_1B_2} + \overrightarrow{C_1C_2} = \vec{0}$ suy ra $\overrightarrow{A_2B_1} + \overrightarrow{B_2C_1} + \overrightarrow{C_2A_1} = \vec{0}$.

Suy ra hai tam giác $A_1B_1C_1$ và $A_2B_2C_2$ có cùng trọng tâm là $G$, cũng là trọng tâm của lục giác $A_1A_2B_1B_2C_1C_2$. Dựng tam giác $MNP$ sao cho $\overrightarrow{PN} = \overrightarrow{A_2B_1}; \; \overrightarrow{NM} = \overrightarrow{B_2C_1}; \; \overrightarrow{MP} = \overrightarrow{C_2A_1}$. Do $A_2B_1 = B_2C_1 = C_2A_1$ nên tam giác $MNP$ đều. Giả sử các đường thẳng $A_2B_1, B_2C_1, C_2A_1$ cắt nhau tạo thành tam giác $DEF$ thì tam giác $DEF$ đều.

Ta chứng minh được sáu tam giác nhỏ nằm ở phía ngoài của lục giác $(H)$ bằng nhau. Xét một đường chéo bất kì của lục giác $(H)$, chẳng hạn $A_1B_2$, ta thấy hai tứ giác $A_1A_2B_1B_2$ và $A_1C_2C_1B_2$ bằng nhau và đối xứng với nhau qua $A_1B_2$. Suy ra $(H)$ có trục đối xứng là $A_1B_2$, nên trọng tâm $G$ của $(H)$ thuộc $A_1B_2$. Tương tự $G$ cũng thuộc $B_1C_2$ và $C_1A_2$. Vậy $A_1B_2, B_1C_2, C_1A_2$ đồng quy tại $G$ (đpcm). $\blacksquare$

---

**Bài toán 7.** *Cho tam giác đều $ABC$, $M$ là một điểm thuộc miền trong tam giác $ABC$. Gọi $A', B', C'$ lần lượt là các điểm đối xứng của $M$ qua các cạnh $BC, CA, AB$. Chứng minh hai tam giác $ABC$ và $A'B'C'$ có cùng trọng tâm.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/414/figures/09-hinh-5.svg' | relative_url }}" alt="Hình 5 — Bài toán 7">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** *(h. 5).* Qua $M$ kẻ các đường thẳng song song với các cạnh của tam giác $ABC$ cắt các cạnh tại $E, F, K, I, P, Q$. Dễ thấy các tam giác $MEF, MKI, MPQ$ là các tam giác đều, từ đó

$$\overrightarrow{MA'} + \overrightarrow{MB'} + \overrightarrow{MC'} = \overrightarrow{ME} + \overrightarrow{MF} + \overrightarrow{MK} + \overrightarrow{MI} + \overrightarrow{MP} + \overrightarrow{MQ} = \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = 3\overrightarrow{MG} = 3\overrightarrow{MG'}$$

($G, G'$ lần lượt là trọng tâm các tam giác $ABC, A'B'C'$). Do đó $G \equiv G'$. $\blacksquare$

---

### Bài tập

1. Cho đa giác $A_1A_2\dots A_n$ và một đường thẳng $d$. Gọi $B_1, B_2, \dots, B_n$ lần lượt là chân đường vuông góc hạ từ $A_1, A_2, \dots, A_n$ xuống đường thẳng $d$. Biết rằng $\overrightarrow{A_1B_1} + \overrightarrow{A_2B_2} + \dots + \overrightarrow{A_nB_n} = \vec{0}$. Chứng minh rằng đường thẳng $d$ luôn đi qua một điểm cố định.
2. Cho tam giác $ABC$, $M$ là một điểm trong tam giác. Gọi $A', B', C'$ lần lượt là các điểm đối xứng của $M$ qua trung điểm các cạnh $BC, CA, AB$. Chứng minh rằng trọng tâm của tam giác $A'B'C'$ đối xứng với $M$ qua trọng tâm của tam giác $ABC$.
3. Cho hai tam giác đều $ABC, A'B'C'$ bằng nhau sắp xếp ở vị trí sao cho phần giao của chúng là một lục giác $A_1A_2B_1B_2C_1C_2$ với $A_1, A_2$ thuộc cạnh $BC$; $B_1, B_2$ thuộc cạnh $CA$; $C_1, C_2$ thuộc cạnh $AB$. Chứng minh rằng hai tam giác $ABC$ và $A'B'C'$ có cùng trọng tâm khi và chỉ khi hai tam giác $A_1B_1C_1$ và $A_2B_2C_2$ có cùng trọng tâm.
4. Cho tam giác $ABC$. Hãy dựng điểm $M$ thuộc miền ngoài tam giác $ABC$ đồng thời thuộc miền trong góc $BAC$ sao cho $\overrightarrow{MH} - \overrightarrow{MI} - \overrightarrow{MK} = \vec{0}$, trong đó $H, I, K$ thứ tự là chân các đường vuông góc hạ từ $M$ xuống các đường thẳng $BC, AC$ và $AB$.
