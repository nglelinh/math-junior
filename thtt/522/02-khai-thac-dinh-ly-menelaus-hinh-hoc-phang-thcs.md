---
layout: thtt_article
title: "Khai thác định lý Menelaus vào giải toán hình học phẳng bậc THCS"
slug: "02-khai-thac-dinh-ly-menelaus-hinh-hoc-phang-thcs"
section: "Dành cho Trung học Cơ sở"
author: "Bùi Minh Trung (GV THCS Mỹ Long Nam, Cầu Ngang, Trà Vinh)"
issue: 522
month: 12
year: 2020
magazine_pages: "2–9"
pages: "2–9"
lang: vi
permalink: /thtt/522/02-khai-thac-dinh-ly-menelaus-hinh-hoc-phang-thcs/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/portrait-menelaus.webp' | relative_url }}" alt="Chân dung nhà toán học Menelaus (70 – 130 SCN)">
  <figcaption>Menelaus (70 – 130 SCN)</figcaption>
</figure>

Ông là sinh viên trường Đại học Alexandria cổ đại, là giảng viên ở đó. Người ta cho rằng ông đã viết sáu tác phẩm về dây cung trong một đường tròn nhưng bị thất lạc. Ngày nay, người ta tìm thấy một bộ sách của ông tựa đề là *Sphaerics* bằng tiếng Ả rập, nguyên văn bằng tiếng Hy Lạp không tìm thấy. Trong bộ này, ông đã tổng quát hóa những kết quả mà Euclid đã tìm ra đối với tam giác phẳng vào tam giác cầu và chính ông là người đầu tiên của nhân loại chứng minh rằng hai tam giác đẳng cự với nhau khi và chỉ khi các góc tương ứng bằng nhau. Trong tập hai, ông viết về lượng giác và tập ba viết về thiên văn học. *Menelaus* đã phát hiện ra một định lý nổi tiếng sau này mang tên ông.

**Định lý Menelaus.** *Cho tam giác $ABC$. Các điểm $A', B', C'$ lần lượt nằm trên các đường thẳng $BC, CA, AB$ sao cho hoặc cả ba điểm $A', B', C'$ đều nằm trên phần kéo dài của ba cạnh, hoặc một trong ba điểm nằm trên phần kéo dài một cạnh và hai điểm còn lại nằm trên hai cạnh của tam giác. Khi đó $A', B', C'$ thẳng hàng khi và chỉ khi*
$$\frac{A'B}{A'C} \cdot \frac{B'C}{B'A} \cdot \frac{C'A}{C'B} = 1.$$

**Chứng minh.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-menelaus-thm.svg' | relative_url }}" alt="Hình vẽ chứng minh định lý Menelaus">
</figure>

- **TH1:** Trong 3 điểm $A', B', C'$ có đúng 2 điểm thuộc cạnh tam giác $ABC$. Giả sử là $B', C'$.

$(\Rightarrow)$ Qua $A$ kẻ đường thẳng song song với $BC$ cắt đường thẳng $B'C'$ tại $M$.

Ta có: $\dfrac{C'A}{C'B} = \dfrac{AM}{A'B}$; $\dfrac{B'C}{B'A} = \dfrac{A'C}{AM}$.

Vậy $\dfrac{A'B}{A'C} \cdot \dfrac{B'C}{B'A} \cdot \dfrac{C'A}{C'B} = \dfrac{AM}{A'B} \cdot \dfrac{A'C}{AM} \cdot \dfrac{A'B}{A'C} = 1$.

$(\Leftarrow)$ Gọi $A''$ là giao điểm của $B'C'$ với $BC$.

Áp dụng định lý Menelaus (phần thuận) ta có $\dfrac{A''B}{A''C} \cdot \dfrac{B'C}{B'A} \cdot \dfrac{C'A}{C'B} = 1$. Mà $\dfrac{A'B}{A'C} \cdot \dfrac{B'C}{B'A} \cdot \dfrac{C'A}{C'B} = 1$ nên $\dfrac{A''B}{A''C} = \dfrac{A'B}{A'C}$. Do $B', C'$ lần lượt thuộc cạnh $CA, AB$ nên $A''$ nằm ngoài cạnh $BC$. Vậy $\dfrac{A''B}{A''C} = \dfrac{A'B}{A'C}$ và $A', A''$ nằm ngoài cạnh $BC$ suy ra $A'' \equiv A'$. Do đó $A', B', C'$ thẳng hàng.

- **TH2:** Trong 3 điểm $A', B', C'$ không có điểm nào thuộc cạnh tam giác $ABC$ được chứng minh tương tự.

Sau đây tác giả xin giới thiệu một số dạng toán hình học phẳng bậc THCS mà lời giải được khai thác chủ yếu từ Định lý Menelaus.

---

### Dạng 1. Chứng minh hai đoạn thẳng bằng nhau

**Thí dụ 1.1.** *(Đề thi HSG huyện Cầu Ngang - 2012)* *Cho $\triangle ABC$ ($AB < AC$) có $AD$ là đường phân giác trong. Đường thẳng qua trung điểm $M$ của cạnh $BC$ song song với $AD$ cắt $AC$ tại $E$ và cắt $AB$ tại $F$. Chứng minh $BF = CE$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex1-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.1">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle ABC$ với ba điểm $F, E, M$ thẳng hàng ta được:
$$\frac{FA}{FB} \cdot \frac{EC}{EA} \cdot \frac{MB}{MC} = 1 \Rightarrow \frac{EC}{FB} = \frac{MC}{MB} \cdot \frac{EA}{FA} = \frac{EA}{FA}.$$
Mặt khác: $\widehat{BAD} = \widehat{AFE}$ (đồng vị); $\widehat{DAE} = \widehat{AEF}$ (so le trong) $\Rightarrow \widehat{AFE} = \widehat{AEF}$ (vì $AD$ là phân giác) $\Rightarrow \triangle AFE$ cân tại $A$ hay $AE = AF$.

Vậy $\dfrac{EC}{FB} = \dfrac{EA}{FA} = 1$ hay $EC = FB$.

**Thí dụ 1.2.** *Cho $\triangle ABC$, gọi $I$ là trung điểm của $BC$. Qua $I$ kẻ đường thẳng $d_1$ cắt $CA, AB$ lần lượt tại $M, N$ và $d_2$ cắt cạnh $CA, AB$ lần lượt tại $P, Q$. Đường thẳng $PN$ cắt cạnh $BC$ tại $E$ và đường thẳng $QM$ cắt $BC$ tại $F$. Chứng minh $IE = IF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex1-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.2">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle ABC$ với ba điểm $M, N, I$ thẳng hàng:
$$\frac{NA}{NB} \cdot \frac{IB}{IC} \cdot \frac{MC}{MA} = 1 \Rightarrow \frac{MC}{MA} \cdot \frac{NA}{NB} = 1 \quad (1).$$
Áp dụng định lý Menelaus cho $\triangle ABC$ với ba điểm $I, P, Q$ thẳng hàng:
$$\frac{IC}{IB} \cdot \frac{PA}{PC} \cdot \frac{QB}{QA} = 1 \Rightarrow \frac{QB}{QA} \cdot \frac{PA}{PC} = 1 \quad (2).$$
Từ (1) và (2) ta có:
$$\frac{MC}{MA} \cdot \frac{NA}{NB} = \frac{QB}{QA} \cdot \frac{PA}{PC} \Rightarrow \frac{PC}{PA} \cdot \frac{NA}{NB} = \frac{QB}{QA} \cdot \frac{MA}{MC} \quad (3).$$
Tương tự, áp dụng định lý Menelaus cho $\triangle ABC$ với hai bộ ba điểm $N, E, P$ và $Q, M, F$ thẳng hàng:
$$\frac{EB}{EC} \cdot \frac{PC}{PA} \cdot \frac{NA}{NB} = \frac{FC}{FB} \cdot \frac{QB}{QA} \cdot \frac{MA}{MC} = 1 \quad (4).$$
Từ (3) và (4) suy ra $\dfrac{EB}{EC} = \dfrac{FC}{FB}$.

Do đó: $\dfrac{EB}{EC + EB} = \dfrac{FC}{FB + FC}$, nên $\dfrac{EB}{BC} = \dfrac{FC}{BC}$.

Suy ra $EB = FC$ hay $EI = FI$ (đpcm).

**Thí dụ 1.3.** *Cho tam giác $ABC$. Trên các cạnh $AC, AB$ lần lượt lấy hai điểm $D$ và $E$ sao cho $\dfrac{CD}{DA} = \dfrac{AE}{EB} = \dfrac{1 + \sqrt{5}}{2}$. Hai đường thẳng $BD$ và $CE$ cắt nhau tại $O$. Chứng minh rằng $OB = OD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex1-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.3">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle ABD$ với ba điểm $E, O, C$ thẳng hàng ta được:
$$\frac{EA}{EB} \cdot \frac{OB}{OD} \cdot \frac{CD}{CA} = 1 \quad (1).$$
Từ giả thiết:
$$\frac{CD}{DA} = \frac{AE}{EB} = \frac{1 + \sqrt{5}}{2} \Rightarrow \frac{CD}{CA} = \frac{1 + \sqrt{5}}{3 + \sqrt{5}} \quad (2).$$
Thay (2) vào (1) ta có: $\dfrac{1 + \sqrt{5}}{2} \cdot \dfrac{OB}{OD} \cdot \dfrac{1 + \sqrt{5}}{3 + \sqrt{5}} = 1$.

Suy ra $\dfrac{OB}{OD} = 1$ hay $OB = OD$.

**Thí dụ 1.4.** *Cho tam giác $ABC$, trên các cạnh $AB, BC, CA$ lần lượt lấy $C', A', B'$ sao cho $AA', BB', CC'$ đồng quy tại $O$. Vẽ đường thẳng $d$ qua $O$ song song với $AC$ lần lượt cắt $A'B'$ tại $K$, cắt $B'C'$ tại $M$. Chứng minh $OK = OM$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex1-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.4">
</figure>

**Lời giải.** Gọi $D$ là giao điểm của $AC$ và $A'M$, và $I$ là giao điểm của $B'C'$ và $AA'$.

Áp dụng định lý Menelaus cho $\triangle AOB$ với cát tuyến $C'IB'$ có:
$$\frac{B'O}{B'B} \cdot \frac{IA}{IO} \cdot \frac{C'B}{C'A} = 1 \quad (1).$$
Cho $\triangle AOB'$ với cát tuyến $BA'C$ có:
$$\frac{A'A}{A'O} \cdot \frac{BO}{BB'} \cdot \frac{CB'}{CA} = 1 \quad (2).$$
Cho $\triangle ABB'$ với cát tuyến $COC'$ có:
$$\frac{C'A}{C'O} \cdot \frac{OB}{OB'} \cdot \frac{CB'}{CA} = 1 \quad (3).$$
Từ (1), (2) và (3) suy ra $\dfrac{A'O}{A'A} = \dfrac{IO}{IA}$.

Mà $\dfrac{A'O}{A'A} = \dfrac{MO}{DA}$ và $\dfrac{IO}{IA} = \dfrac{OM}{AB'}$, do đó:
$$DA = AB' \Rightarrow OK = OM.$$

**Thí dụ 1.5.** *Cho tam giác $ABC$ có $AB = 4\text{ cm}$; $AC = 3\text{ cm}$. Trên cạnh $AB, AC$ lần lượt lấy các điểm $D$ và $E$ sao cho $AD = 2AE$. Điểm $F$ chia trong đoạn thẳng $DE$ theo tỉ số $\dfrac{3}{2}$ (nghĩa là $\dfrac{FD}{FE} = \dfrac{3}{2}$). Tia $AF$ cắt $BC$ tại $M$. Chứng minh rằng $M$ là trung điểm của $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex1-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 1.5">
</figure>

**Lời giải.** Gọi $N$ là giao điểm của $ED$ và $BC$. Áp dụng định lý Menelaus cho $\triangle DNB$ với cát tuyến $AFM$ có:
$$\frac{MN}{MB} \cdot \frac{AB}{AD} \cdot \frac{FD}{FN} = 1 \quad (1).$$
Tương tự cho $\triangle ENC$ với cát tuyến $AFM$ có:
$$\frac{MN}{MC} \cdot \frac{AC}{AE} \cdot \frac{FE}{FN} = 1 \quad (2).$$
Từ (1) và (2) suy ra:
$$\frac{MN}{MB} \cdot \frac{AB}{AD} \cdot \frac{FD}{FN} = \frac{MN}{MC} \cdot \frac{AC}{AE} \cdot \frac{FE}{FN}.$$
Thay $AB = 4\text{ cm}$; $AC = 3\text{ cm}$; $FD = 1{,}5\,FE$ và $AD = 2AE$ ta được:
$$\frac{MN}{MB} \cdot \frac{4}{2AE} \cdot \frac{1{,}5\,FE}{FN} = \frac{MN}{MC} \cdot \frac{3}{AE} \cdot \frac{FE}{FN} \Rightarrow MC = MB.$$

---

### Dạng 2. Chứng minh các hệ thức

**Thí dụ 2.1. (Định lý Van Aubel)** *Trên ba cạnh $BC, CA, AB$ của tam giác $ABC$ lần lượt lấy ba điểm $D, E, F$ sao cho $AD, BE, CF$ đồng quy tại điểm $H$. Chứng minh $\dfrac{AE}{EC} + \dfrac{AF}{BF} = \dfrac{AH}{HD}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex2-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.1 — Định lý Van Aubel">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle ACD$ với 3 điểm $B, H, E$ thẳng hàng:
$$\frac{EA}{EC} \cdot \frac{BC}{BD} \cdot \frac{HD}{HA} = 1 \Rightarrow \frac{AE}{EC} = \frac{BD}{BC} \cdot \frac{AH}{HD} \quad (1).$$
Áp dụng định lý Menelaus cho $\triangle ABD$ với 3 điểm $F, H, C$ thẳng hàng ta được:
$$\frac{AF}{BF} = \frac{CD}{CB} \cdot \frac{HA}{HD} \quad (2).$$
Cộng vế theo vế (1) và (2) ta có:
$$\frac{AE}{EC} + \frac{AF}{BF} = \frac{BD}{BC} \cdot \frac{AH}{HD} + \frac{CD}{BC} \cdot \frac{AH}{HD} = \frac{AH}{HD} \cdot \left(\frac{BD}{BC} + \frac{CD}{BC}\right) = \frac{AH}{HD} \cdot \frac{BC}{BC} = \frac{AH}{HD}.$$

**Thí dụ 2.2.** *Cho $\triangle ABC$ có trung tuyến $AM$. Trên đoạn $AM$ lấy $I$ sao cho $AI = 4MI$. Đường thẳng $BI$ cắt $AC$ tại $P$. Chứng minh rằng: $PA = 2PC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex2-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.2">
</figure>

**Lời giải.** Áp dụng định lí Menelaus cho $\triangle AMC$ với ba điểm $B, I, P$ thẳng hàng ta có:
$$\frac{PC}{PA} \cdot \frac{IA}{IM} \cdot \frac{BM}{BC} = 1.$$
Suy ra: $\dfrac{PC}{PA} = \dfrac{IM}{IA} \cdot \dfrac{BC}{BM} = \dfrac{1}{2} \Rightarrow PA = 2PC$.

**Thí dụ 2.3.** *Cho tam giác $ABC$ không cân tại $A$ có các phân giác trong $BD, CE$ và trọng tâm $G$ thỏa mãn $G, E, D$ thẳng hàng. Chứng minh rằng: $\dfrac{1}{a} = \dfrac{1}{b} + \dfrac{1}{c}$ ($a = BC; b = AC; c = AB$).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex2-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.3">
</figure>

**Lời giải.** Kéo dài $ED$ cắt $BC$ tại $I$, kẻ trung tuyến $AM$. Đặt $BM = MC = x$.

Áp dụng Menelaus vào $\triangle AMC$ với ba điểm $G, D, I$ thẳng hàng ta có:
$$\frac{MG}{GA} \cdot \frac{AD}{DC} \cdot \frac{CI}{MI} = 1 \Leftrightarrow \frac{1}{2} \cdot \frac{c}{a} \cdot \frac{CI}{CI + x} = 1 \Leftrightarrow \frac{CI + x}{CI} = \frac{c}{2a} \Leftrightarrow \frac{x}{CI} = \frac{c}{2a} - 1.$$
Áp dụng Menelaus vào $\triangle ABC$ với ba điểm $E, D, I$ thẳng hàng ta có:
$$\frac{BE}{EA} \cdot \frac{AD}{DC} \cdot \frac{CI}{BI} = 1 \Leftrightarrow \frac{a}{b} \cdot \frac{c}{a} \cdot \frac{CI}{2x + CI} = 1 \Leftrightarrow \frac{CI + 2x}{CI} = \frac{c}{b} \Leftrightarrow \frac{x}{CI} = \frac{\dfrac{c}{b} - 1}{2}.$$
Suy ra:
$$\frac{c}{2a} - 1 = \frac{\dfrac{c}{b} - 1}{2} \Rightarrow cb = ac + ab \Rightarrow \frac{1}{a} = \frac{1}{b} + \frac{1}{c}.$$

**Thí dụ 2.4.** *Cho tứ giác $ABCD$. $AB$ cắt $CD$ tại $E$, $BC$ cắt $AD$ tại $I$, đường chéo $AC$ cắt $BD$ và $EI$ lần lượt tại $M$ và $N$. Chứng minh rằng $\dfrac{MA}{MC} = \dfrac{NA}{NC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex2-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.4">
</figure>

**Lời giải.** Áp dụng định lí Menelaus cho $\triangle AEC$ có $B, M, D$ thẳng hàng, ta có:
$$\frac{MA}{MC} \cdot \frac{DC}{DE} \cdot \frac{BE}{BA} = 1.$$
Tương tự với tam giác $ABC$ có $N, I, E$ thẳng hàng, ta có:
$$\frac{NA}{NC} \cdot \frac{IC}{IB} \cdot \frac{EB}{EA} = 1.$$
Suy ra: $\dfrac{MA}{MC} \cdot \dfrac{DC}{DE} \cdot \dfrac{BE}{BA} = \dfrac{NA}{NC} \cdot \dfrac{IC}{IB} \cdot \dfrac{EB}{EA}$.

Do đó: $\dfrac{MA}{MC} = \dfrac{NA}{NC} \cdot \dfrac{IC}{IB} \cdot \dfrac{DE}{DC} \cdot \dfrac{AB}{AE} \quad (1)$.

Trong $\triangle BEC$ có $I, D, A$ thẳng hàng, ta có:
$$\frac{IC}{IB} \cdot \frac{AB}{AE} \cdot \frac{DE}{DC} = 1 \quad (2).$$
Từ (1) và (2) ta được: $\dfrac{MA}{MC} = \dfrac{NA}{NC}$.

**Thí dụ 2.5.** *(Đề thi HSG tỉnh Trà Vinh – 2019)* *Cho $\triangle ABC$ vuông cân tại $A$, $CM$ là đường trung tuyến. Từ $A$ vẽ đường thẳng vuông với $CM$ cắt $BC$ ở $H$. Tính tỉ số $\dfrac{BH}{HC}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex2-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 2.5">
</figure>

**Lời giải.** Gọi $I$ là giao điểm của $CM$ và $AH$. Áp dụng định lý Menelaus cho $\triangle CMB$ với ba điểm $A, I, H$ thẳng hàng ta được:
$$\frac{AM}{AB} \cdot \frac{IC}{IM} \cdot \frac{HB}{HC} = 1 \Rightarrow \frac{HB}{HC} = \frac{AB}{AM} \cdot \frac{IM}{IC} = 2 \cdot \frac{IM}{IC}.$$
Mặt khác, $\triangle AMC \sim \triangle IAC \Rightarrow \dfrac{IC}{IA} = \dfrac{AC}{AM} = 2$;
$$\triangle AMC \sim \triangle IMA \Rightarrow \frac{IM}{IA} = \frac{AM}{AC} = \frac{1}{2} \Rightarrow IC = 2IA = 4IM.$$
Vậy $\dfrac{BH}{HC} = 2 \cdot \dfrac{1}{4} = \dfrac{1}{2}$.

---

### Dạng 3. Chứng minh tính chất đồng quy, thẳng hàng

**Thí dụ 3.1.** *Cho $\triangle ABC$ lấy $E, F, M$ theo thứ tự trên cạnh $AC, AB, BC$ sao cho $EF \parallel BC$, $MB = MC$. Chứng minh $CF, BE, AM$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex3-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3.1">
</figure>

**Lời giải.** Từ $A$ kẻ đường thẳng song song với $BC$ cắt $BE$ tại $N$, gọi $I$ là giao điểm của $AM$ và $BE$. Ta có:
$$\frac{AF}{BF} = \frac{AE}{EC} = \frac{AN}{BC}; \quad \frac{MI}{AI} = \frac{BM}{AN} \ (AN \parallel BC); \quad \frac{BC}{MC} = 2 \ (M \text{ là trung điểm } BC).$$
Suy ra $\dfrac{AF}{BF} \cdot \dfrac{BC}{MC} \cdot \dfrac{MI}{AI} = \dfrac{AN}{BC} \cdot 2 \cdot \dfrac{BM}{AN} = 1$.

Áp dụng định lý Menelaus đảo cho $\triangle ABM$ thì $F, I, C$ thẳng hàng. Từ đó $CF, BE, AM$ đồng quy.

**Thí dụ 3.2.** *Cho $\triangle ABC$ có các đường phân giác $BE, CF$. Đường phân giác ngoài tại đỉnh $A$ của $\triangle ABC$ cắt đường thẳng $BC$ tại $D$. Chứng minh ba điểm $D, E, F$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex3-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3.2">
</figure>

**Lời giải.** Xét $\triangle ABC$ với $AD, BE, CF$ là các đường phân giác ta có:
$$\frac{DC}{DB} = \frac{AC}{AB}; \quad \frac{FB}{FA} = \frac{BC}{AC}; \quad \frac{EA}{EC} = \frac{AB}{BC}.$$
Xét $\triangle ABC$ với $D \in BC, F \in AB, E \in AC$ và
$$\frac{DC}{DB} \cdot \frac{FB}{FA} \cdot \frac{EA}{EC} = \frac{AC}{AB} \cdot \frac{BC}{AC} \cdot \frac{AB}{BC} = 1.$$
Do đó theo định lý Menelaus đảo suy ra $D, F, E$ thẳng hàng (đpcm).

**Thí dụ 3.3. (Định lý Newton)** *Cho tứ giác $ABCD$ ngoại tiếp đường tròn $(O)$. Gọi $M, N, P, Q$ lần lượt là các tiếp điểm của $(O)$ với $AB, BC, CD, DA$. Chứng minh rằng: Các đường thẳng $NP, MQ, BD$ đồng quy.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex3-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3.3 — Định lý Newton">
</figure>

**Lời giải.** Gọi $I$ là giao của $QM$ và $BD$. Áp dụng định lý Menelaus cho tam giác $ABD$ với 3 điểm $Q, M, I$ thẳng hàng ta có $\dfrac{QA}{QD} \cdot \dfrac{ID}{IB} \cdot \dfrac{MB}{MA} = 1$. Mà $MA = QA$ nên suy ra $\dfrac{MB}{QD} \cdot \dfrac{ID}{IB} = 1$. Ta có $MB = NB$, $DQ = DP$, $PC = NC$ nên
$$\frac{NB}{DP} \cdot \frac{ID}{IB} = 1 \Rightarrow \frac{PC}{PD} \cdot \frac{ID}{IB} \cdot \frac{NB}{NC} = 1.$$
Do đó theo định lý Menelaus đảo thì $I, N, P$ thẳng hàng.

**Thí dụ 3.4.** *Cho đường tròn $(O; R)$ đường kính $AB$. Qua $B$ kẻ tiếp tuyến $d$ của đường tròn $(O)$. $MN$ là một đường kính thay đổi của đường tròn ($M$ không trùng với $A, B$). Các đường thẳng $AM$ và $AN$ cắt đường thẳng $d$ lần lượt tại $C$ và $D$. Gọi $I$ là giao điểm của $CO$ và $BM$. Đường thẳng $AI$ cắt đường tròn $(O)$ tại điểm thứ hai là $E$. Chứng minh ba điểm $C, E, N$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex3-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3.4">
</figure>

**Lời giải.** Gọi $F$ là giao điểm của $AE$ với $d$. Áp dụng định lý Menelaus vào $\triangle ACO$ với ba điểm $B, I, M$ ta có:
$$\frac{BA}{BO} \cdot \frac{IO}{IC} \cdot \frac{MC}{MA} = 1 \Rightarrow \frac{IO}{IC} = \frac{MA}{2MC} \quad (1).$$
Tương tự với $\triangle BCO$ và ba điểm $A, I, F$ thẳng hàng ta có:
$$\frac{IO}{IC} = \frac{FB}{2FC} \quad (2).$$
Từ (1) và (2) ta có: $\dfrac{MA}{MC} = \dfrac{FB}{FC}$. Do đó $MF \parallel AB$ (định lí Thales đảo) mà $AB \perp BC \Rightarrow MF \perp BC \Rightarrow \widehat{MFC} = 90^\circ$.

Ta lại có $\widehat{EFB} = \widehat{EBA}$ (cùng phụ với $\widehat{EAB}$); $\widehat{EBA} = \widehat{EMC}$ (tứ giác $AMEB$ nội tiếp) $\Rightarrow \widehat{EFB} = \widehat{EMC} \Rightarrow$ tứ giác $MEFC$ nội tiếp $\Rightarrow \widehat{MEC} = \widehat{MFC} = 90^\circ$. Do đó: $ME \perp EC \quad (3)$.

Lại có $\widehat{MEN} = 90^\circ$ (góc nội tiếp chắn nửa đường tròn) $\Rightarrow ME \perp EN \quad (4)$. Từ (3) và (4) suy ra $C, E, N$ thẳng hàng.

**Thí dụ 3.5.** *Cho tam giác không cân nội tiếp đường tròn $(O)$. Tiếp tuyến của $(O)$ tại $A$ cắt $BC$ ở $M$, tiếp tuyến của $(O)$ tại $B$ cắt $AC$ tại $N$, tiếp tuyến của $(O)$ tại $C$ cắt $AB$ tại $P$. Chứng minh $M, N, P$ thẳng hàng.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex3-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 3.5">
</figure>

**Lời giải.** Ta có: $\widehat{NBC} = \widehat{NAB}$ suy ra $\triangle NBC$ đồng dạng với $\triangle NAB$. Suy ra:
$$\frac{NB}{NA} = \frac{NC}{NB} = \frac{BC}{AB} \Rightarrow \frac{NB}{NA} \cdot \frac{NC}{NB} = \frac{BC^2}{AB^2} \Rightarrow \frac{NC}{NA} = \frac{BC^2}{AB^2}.$$
Tương tự ta có: $\dfrac{MB}{MC} = \dfrac{AB^2}{AC^2}$, $\dfrac{PA}{PB} = \dfrac{AC^2}{BC^2}$. Do đó:
$$\frac{MB}{MC} \cdot \frac{NC}{NA} \cdot \frac{PA}{PB} = \frac{AB^2}{AC^2} \cdot \frac{BC^2}{AB^2} \cdot \frac{AC^2}{BC^2} = 1.$$
Áp dụng định lí Menelaus đảo cho tam giác $ABC$ thì $M, N, P$ thẳng hàng.

---

### Dạng 4. Các bài toán liên quan đến diện tích

**Thí dụ 4.1.** *Cho $\triangle ABC$, $M$ trên cạnh $AB$ thỏa mãn $AM = \dfrac{1}{2}MB$, $N$ trên cạnh $BC$ thỏa mãn $CN = 2NB$, gọi $E$ là giao điểm của $AN$ và $CM$. Tính diện tích của tam giác $BEC$ biết diện tích $ABC$ bằng $1$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex4-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.1">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle ABN$ với ba điểm $M, E, C$ thẳng hàng ta có:
$$\frac{MA}{MB} \cdot \frac{CB}{CN} \cdot \frac{EN}{EA} = \frac{1}{2} \cdot \frac{3}{2} \cdot \frac{EN}{EA} = 1 \Rightarrow \frac{EN}{EA} = \frac{4}{3}$$
$$\Rightarrow S_{\triangle BEN} = \frac{4}{3} S_{\triangle ABE}; \quad S_{\triangle CNE} = \frac{4}{3} S_{\triangle AEC}$$
$$\Rightarrow S_{\triangle BEC} = \frac{4}{3}(S_{\triangle ABE} + S_{\triangle ACE}) = \frac{4}{3}(S_{\triangle ABC} - S_{\triangle BEC})$$
$$\Rightarrow \frac{7}{4} S_{\triangle BCE} = \frac{4}{3} S_{\triangle ABC} \Rightarrow S_{\triangle BEC} = \frac{4}{7}.$$

**Thí dụ 4.2.** *Cho $\triangle ABC$ có đường trung tuyến $AM$. Lấy điểm $N$ trên $AM$ sao cho $AN = 3NM$. Nối $BN$ cắt $AC$ tại $P$. Tính $\dfrac{S_{\triangle ABP}}{S_{\triangle BCP}}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex4-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.2">
</figure>

**Lời giải.** Vẽ $BH \perp AC$, ta có:
$$S_{\triangle ABP} = \frac{1}{2} AP \cdot BH, \quad S_{\triangle BCP} = \frac{1}{2} CP \cdot BH \Rightarrow \frac{S_{\triangle ABP}}{S_{\triangle BCP}} = \frac{AP}{CP}.$$
Áp dụng định lý Menelaus cho $\triangle ACM$ với ba điểm $B, N, P$ thẳng hàng:
$$\frac{MB}{BC} \cdot \frac{CP}{PA} \cdot \frac{AN}{NM} = 1 \Rightarrow \frac{1}{2} \cdot \frac{CP}{PA} \cdot 3 = 1 \Rightarrow \frac{AP}{CP} = \frac{3}{2}.$$
Vậy $\dfrac{S_{\triangle ABP}}{S_{\triangle BCP}} = \dfrac{3}{2}$.

**Thí dụ 4.3.** *Cho $\triangle ABC$. Trên cạnh $AB$ lấy điểm $D$ sao cho $BD = 3DA$. Trên cạnh $BC$ lấy điểm $E$ sao cho $BE = 4EC$. Gọi $F$ là giao điểm của $AE$ và $CD$. Chứng minh rằng $FD = FC$ và $S_{ABC} = 2S_{AFB}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex4-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.3">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle BDC$ với ba điểm $A, F, E$ thẳng hàng:
$$\frac{AD}{AB} \cdot \frac{FC}{FD} \cdot \frac{EB}{EC} = 1 \Rightarrow \frac{1}{4} \cdot \frac{FC}{FD} \cdot \frac{4}{1} = 1.$$
Do đó $FD = FC$. Áp dụng định lý Menelaus cho $\triangle ABE$ với ba điểm $C, F, D$ thẳng hàng:
$$\frac{CE}{CB} \cdot \frac{FA}{FE} \cdot \frac{DB}{DA} = 1 \Rightarrow \frac{1}{5} \cdot \frac{FA}{FE} \cdot \frac{3}{1} = 1 \Rightarrow FA = \frac{5}{3} FE \Rightarrow S_{ABF} = \frac{5}{8} S_{ABE}.$$
Mà $S_{ABE} = \dfrac{4}{5} S_{ABC} \Rightarrow S_{ABF} = \dfrac{5}{8} \cdot \dfrac{4}{5} S_{ABC} = \dfrac{1}{2} S_{ABC}$.

Vậy $S_{ABC} = 2S_{AFB}$.

**Thí dụ 4.4.** *Cho tam giác $ABC$, trên cạnh $AB, AC$ lần lượt lấy các điểm $E, F$ sao cho $BE = \dfrac{1}{4}BA$, $AF = \dfrac{4}{5}AC$. Gọi $M$ là giao điểm của $BF$ và $CE$. Biết $S_{\triangle AMB} = 2$, tính diện tích tam giác $ABC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex4-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.4">
</figure>

**Lời giải.** Gọi $N, P$ lần lượt là chân đường vuông góc kẻ từ $M$ xuống $AB$, $C$ xuống $AB$. Xét tam giác $AEC$ với $B, M, F$ thẳng hàng ta có:
$$\frac{BA}{BE} \cdot \frac{ME}{MC} \cdot \frac{FC}{FA} = 1 \Rightarrow 4 \cdot \frac{ME}{MC} \cdot \frac{1}{4} = 1 \Rightarrow MC = ME \Rightarrow \frac{S_{\triangle AMB}}{S_{\triangle ABC}} = \frac{MN}{CP} = \frac{1}{2}.$$
Do đó $S_{\triangle ABC} = 2S_{\triangle AMB} = 4$.

**Thí dụ 4.5.** *Cho hai điểm $I, J$ trên các cạnh $AB, AC$ của $\triangle ABC$. Giả sử $\dfrac{AI}{IB} = m$, $\dfrac{CJ}{JA} = n$. Gọi $K$ là giao điểm của $CI$ và $BJ$. Tính $\dfrac{S_{KJC}}{S_{KIB}}$?*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex4-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 4.5">
</figure>

**Lời giải.** Áp dụng Menelaus cho $\triangle ABJ$ với cát tuyến $CKI$ ta có: $\dfrac{CJ}{CA} \cdot \dfrac{IA}{IB} \cdot \dfrac{KB}{KJ} = 1$.

Ta có:
$$\frac{IA}{IB} = m, \quad \frac{CJ}{CA} = \frac{CJ}{CJ + JA} = \frac{n}{n + 1} \Rightarrow \frac{KB}{KJ} = \frac{n + 1}{mn}.$$
Tương tự, xét $\triangle AIC$ với cát tuyến $BKJ$ ta có: $\dfrac{BI}{BA} \cdot \dfrac{JA}{JC} \cdot \dfrac{KC}{KI} = 1$.

Ta có:
$$\frac{IB}{BA} = 1 - \frac{AI}{BA} = 1 - \frac{AI}{BI + IA} = 1 - \frac{m}{m + 1} = \frac{1}{m + 1}; \quad \frac{JA}{JC} = \frac{1}{n} \Rightarrow \frac{KC}{KI} = n(m + 1).$$
Do đó:
$$\frac{S_{KJC}}{S_{KIB}} = \frac{KJ \cdot KC}{KI \cdot KB} = \frac{KJ}{KB} \cdot \frac{KC}{KI} = \frac{mn}{n + 1} \cdot n(m + 1) = \frac{mn^2(m + 1)}{n + 1}.$$

*(Lưu ý: Trên bản in gốc của tạp chí có lỗi in ấn ở dòng cuối là $\frac{mn}{n+1}\cdot\frac{1}{n(m+1)} = \frac{m}{(n+1)(m+1)}$ do nhầm $\frac{KC}{KI}$ thành $\frac{KI}{KC}$.)*

---

### Dạng 5. Một số dạng toán chứng minh khác

**Thí dụ 5.1.** *Cho tam giác $ABC$ vuông tại $A$ ($AB > AC$), kẻ đường cao $AH$. Vẽ $AD$ là tia phân giác của góc $BAH$ ($D$ thuộc $BH$). Gọi $M$ là trung điểm của cạnh $AB$, $E$ là giao điểm của các đường thẳng $MD$ và $AH$. Chứng minh $CE \parallel AD$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex5-1.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5.1">
</figure>

**Lời giải.** Áp dụng định lý Menelaus vào tam giác $AHB$ với ba điểm $E; D; M$ thẳng hàng. Ta có:
$$\frac{EH}{EA} \cdot \frac{DB}{DH} \cdot \frac{MA}{MB} = 1 \Rightarrow \frac{EH}{EA} = \frac{DH}{DB} \quad (1).$$
Theo tính chất đường phân giác: $\dfrac{DH}{DB} = \dfrac{AH}{AB} \quad (2)$.

Lại có: $\triangle HAC \sim \triangle HBA \Rightarrow \dfrac{AH}{AB} = \dfrac{CH}{CA} \quad (3)$.

Xét $\triangle ACD$ có $\widehat{ADC} = \widehat{DAC}$ (vì cùng phụ với $\widehat{BAD} = \widehat{HAD}$) $\Rightarrow \triangle ACD$ cân tại $C \Rightarrow CA = CD \quad (4)$. Từ (1), (2), (3), (4) suy ra:
$$\frac{EH}{EA} = \frac{CH}{CD} \Rightarrow CE \parallel AD.$$

**Thí dụ 5.2.** *(Trích Đề thi vào lớp chuyên Tin, Vĩnh Phúc 2011–2012)* *Cho $\triangle ABC$ có $AB = AC$. Trên các cạnh $AB, AC$ lần lượt lấy các điểm $E, D$ sao cho $DE = DC$. Giả sử đường thẳng đi qua $D$ và trung điểm của đoạn thẳng $EB$ cắt đường thẳng $BC$ tại $F$. Chứng minh rằng đường thẳng $EF$ chia đôi góc $AED$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex5-2.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5.2">
</figure>

**Lời giải.** Gọi $M$ là trung điểm $BE$, $G$ là giao điểm của các đường thẳng $EF, AC$. Ta sẽ chứng minh: $\dfrac{GA}{GD} = \dfrac{EA}{ED}$.

Áp dụng định lý Menelaus cho $\triangle ADM$ với $G, E, F$ thẳng hàng ta có:
$$\frac{GA}{GD} \cdot \frac{FD}{FM} \cdot \frac{EM}{EA} = 1 \Rightarrow \frac{GA}{GD} = \frac{FM}{FD} \cdot \frac{EA}{EM}.$$
Lấy $I \in BC$ sao cho $DI \parallel AB$.

Khi đó $\triangle FMB \sim \triangle FDI$ nên $\dfrac{FM}{FD} = \dfrac{BM}{DI}$.

Do $\triangle ABC$ cân, $DI \parallel AB$ nên $\triangle DCI$ cân, hay $DI = DC = DE$ suy ra:
$$\frac{FM}{FD} = \frac{BM}{DI} = \frac{BM}{DE}.$$
Do $M$ là trung điểm của $BE$ nên $EM = MB$ do đó $\dfrac{EA}{EM} = \dfrac{EA}{MB}$.

Vậy $\dfrac{GA}{GD} = \dfrac{FM}{FD} \cdot \dfrac{EA}{EM} = \dfrac{BM}{DE} \cdot \dfrac{EA}{BM} = \dfrac{EA}{ED}$.

Suy ra $EG$ là phân giác của góc $AED$.

**Thí dụ 5.3.** *Cho hình vuông $ABCD$, $O$ là giao điểm hai đường chéo. Một đường thẳng $d$ thay đổi đi qua $A$ cắt $BC$ tại $M$ và cắt đường thẳng $CD$ tại $N$, đường thẳng $OM$ cắt $BN$ tại $E$ và cắt đường thẳng $CD$ tại $F$. Chứng minh $CE$ vuông góc với $BN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex5-3.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5.3">
</figure>

**Lời giải.** Áp dụng định lý Menelaus cho $\triangle CAN$ với ba điểm $O, M, F$:
$$\frac{OC}{OA} \cdot \frac{MA}{MN} \cdot \frac{FN}{FC} = 1 \Rightarrow \frac{MA}{MN} \cdot \frac{FN}{FC} = 1 \quad (1).$$
Áp dụng định lý Menelaus cho $\triangle BCN$ với ba điểm $M, E, F$ thẳng hàng:
$$\frac{MC}{MB} \cdot \frac{EB}{EN} \cdot \frac{FN}{FC} = 1 \quad (2).$$
Từ (1) và (2) suy ra: $\dfrac{MA}{MN} = \dfrac{MC}{MB} \cdot \dfrac{EB}{EN} \quad (3)$.

Theo định lý Thales ta có: $\dfrac{MA}{MN} = \dfrac{MB}{MC} = \dfrac{AB}{CN} = \dfrac{BC}{CN} \quad (4)$.

Từ (3) và (4) suy ra $\dfrac{MC}{MB} \cdot \dfrac{EB}{EN} = \dfrac{BC}{CN}$ hay $\dfrac{EB}{EN} = \dfrac{BC}{CN} \cdot \dfrac{MB}{MC}$ nên $\dfrac{EB}{EN} = \dfrac{BC^2}{CN^2}$.

Gọi $CH$ là đường cao trong tam giác $BCN$, khi đó ta có: $BC^2 = BH \cdot BN$, $CN^2 = HN \cdot BN$.

Suy ra: $\dfrac{HB}{HN} = \dfrac{BC^2}{CN^2}$ hay $\dfrac{EB}{EN} = \dfrac{HB}{HN}$.

Do đó $E \equiv H$ nên $CE \perp BN$.

**Thí dụ 5.4.** *Cho tam giác $ABC$ với $\widehat{B} = 90^\circ$, $BC = 3\text{ cm}$ và $AB = 4\text{ cm}$. Trên cạnh $AC$ lấy điểm $D$ sao cho $AD = 1\text{ cm}$, gọi $E$ là trung điểm của $AB$. Kéo dài $DE$ cắt $CB$ tại $F$. Tính độ dài cạnh $BF$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex5-4.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5.4">
</figure>

**Lời giải.** Áp dụng Menelaus cho $\triangle ABC$ với cát tuyến $D, E, F$ có:
$$\frac{EA}{EB} \cdot \frac{FB}{FC} \cdot \frac{DC}{DA} = 1 \quad (1).$$
Mà $AE = EB = 2$, $DA = 1$ và $FC = FB + BC = BF + 3$, $AC = 5$, thay tất cả vào (1) ta được:
$$\frac{2}{2} \cdot \frac{BF}{BF + 3} \cdot \frac{4}{1} = 1 \Rightarrow BF = 1\text{ (cm)}.$$

**Thí dụ 5.5.** *Cho hình thang $ABCD$ ($AB \parallel CD$, $AB < CD$). Lấy $M$ trên $AB$, $N$ trên $CD$ và $P, Q$ trên $MN$ sao cho $\dfrac{AM}{MB} = \dfrac{DN}{NC}$, $\widehat{DPC} = \widehat{ABC}$ và $\widehat{AQB} = \widehat{BCD}$. Chứng minh rằng $P, Q, B, C$ cùng nằm trên một đường tròn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/figures/fig-02-ex5-5.svg' | relative_url }}" alt="Hình vẽ Thí dụ 5.5">
</figure>

**Lời giải.** Gọi $O$ là giao điểm của $AD$ và $BC$, $E$ là giao điểm của $AQ$ và $DP$, $F$ là giao điểm của $CP$ và $QB$. Ta có: $\widehat{EPF} = \widehat{ABC}$ và $\widehat{EQF} = \widehat{BCD} \Rightarrow \widehat{EPF} + \widehat{EQF} = \widehat{ABC} + \widehat{BCD} = 180^\circ$. Do đó tứ giác $PFQE$ nội tiếp. Áp dụng định lý Menelaus cho $\triangle DOP$ với cát tuyến $AEQ$ và $\triangle COP$ với cát tuyến $BFQ$ ta được:
$$\frac{AD}{AO} \cdot \frac{QO}{QP} \cdot \frac{EP}{ED} = 1 \quad \text{và} \quad \frac{BC}{BO} \cdot \frac{QO}{QP} \cdot \frac{FP}{FC} = 1.$$
Suy ra:
$$\frac{AD}{AO} \cdot \frac{QO}{QP} \cdot \frac{EP}{ED} = \frac{BC}{BO} \cdot \frac{QO}{QP} \cdot \frac{FP}{FC}.$$
Vì $AB \parallel CD$ nên $\dfrac{AD}{AO} = \dfrac{BC}{BO}$, suy ra $\dfrac{EP}{ED} = \dfrac{FP}{FC}$.

Do đó $EF \parallel CD \parallel AB$, suy ra:
$$\widehat{ABC} = \widehat{ABQ} + \widehat{QBC} = \widehat{EFQ} + \widehat{QBC} \quad (1).$$
Ta lại có:
$$\widehat{ABC} = \widehat{DPC} = \widehat{EPQ} + \widehat{QPC} = \widehat{EFQ} + \widehat{QPC} \quad (2).$$
Từ (1) và (2) suy ra $\widehat{QBC} = \widehat{QPC}$ nên $P, Q, C, B$ cùng nằm trên một đường tròn.

---

### Tài liệu tham khảo

1. Nguyễn Bá Đang (2015), *279 bài toán hình học phẳng Olympic các nước*, NXB Giáo dục Việt Nam, Hà Nội.
2. Nguyễn Phú Lộc (chủ biên) (2015), *Giáo trình lịch sử Toán học*, NXB Đại học Cần Thơ.
3. Tôn Thân (chủ biên) (2016), *Tài liệu chuyên Toán trung học cơ sở Toán 8 - tập 2*, NXB Giáo dục Việt Nam, Hà Nội.
4. Đặng Đức Trọng, Nguyễn Đức Tấn, Vũ Minh Nghĩa, Nguyễn Anh Hoàng, Nguyễn Đức Hòa (2015), *Chuyên đề bồi dưỡng học sinh khá, giỏi hình học 9*, NXB Đại học Quốc gia TP. Hồ Chí Minh.
5. Bùi Văn Tuyên (2017), *Bài tập nâng cao và một số chuyên đề Toán 8*, NXB Giáo dục Việt Nam, Hà Nội.
6. Một số bài toán được sưu tầm trên mạng Internet.
