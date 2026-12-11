---
layout: thtt_article
title: "Tính số đo góc với học sinh lớp 7"
slug: "01-tinh-so-do-goc-voi-hoc-sinh-lop-7"
section: "Dành cho các bạn Trung học cơ sở"
author: "Hà Đức Vượng (Hà Nam)"
issue: 236
month: "02"
year: 1997
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/236/01-tinh-so-do-goc-voi-hoc-sinh-lop-7/
---

Với một bài toán, việc định hướng để tìm ra lời giải là một công việc rất quan trọng, đặc biệt là với các bạn học sinh lớp 7, mới được tiếp xúc với hình học. Khi các bạn đứng trước một bài tập hình, để có một định hướng cho việc tìm ra lời giải quả thật không phải là một công việc đơn giản chút nào. Do đó tôi muốn trao đổi cùng các bạn vài suy nghĩ về định hướng giải các bài toán "Tính số đo góc".

Trước hết ta để ý đến những tam giác chứa những góc có số đo xác định:

1. Tổng các góc trong một tam giác bằng $180^\circ$. Do đó tam giác cân có $1$ góc có số đo xác định thì các góc còn lại có số đo xác định.
2. Tam giác đều: $3$ góc bằng nhau bằng $60^\circ$.
3. Tam giác vuông cân: $2$ góc bằng nhau bằng $45^\circ$ và $1$ góc $90^\circ$.
4. Tam giác vuông có $1$ cạnh góc vuông bằng nửa cạnh huyền thì góc đối diện với cạnh góc vuông đó bằng $30^\circ$ (nửa tam giác đều).

Vậy nên chăng khi gặp bài toán "tính số đo góc" bạn hãy nghĩ đến việc tính số đo của góc đó thông qua mối liên hệ với các góc của một trong các hình chứa góc có số đo hoàn toàn xác định nêu trên.

*(Thường là chúng ta xét mối liên hệ bằng nhau của $2$ tam giác rồi rút ra góc tương ứng của chúng bằng nhau).*

Nhưng trong bài cho lại không có một hình nào là tam giác đều, tam giác cân, tam giác vuông có cạnh góc vuông bằng nửa cạnh huyền thì sao? Bạn hãy tạo ra một trong các hình đó được không? Tôi cho rằng với suy nghĩ như vậy sẽ giúp bạn vẽ được những đường phụ thích hợp để bạn có thể tìm ra lời giải của bài toán.

Sau đây xin nêu ra một số ví dụ minh họa:

## 1. Tính số đo góc thông qua việc phát hiện ra tam giác vuông có cạnh góc vuông bằng nửa cạnh huyền

### Ví dụ 1
Tính các góc của $\triangle ABC$ biết rằng đường cao $AH$, trung tuyến $AM$ chia $\widehat{BAC}$ thành $3$ góc bằng nhau.

**Lời giải.** Vẽ $MK \perp AC$.

$\triangle ABM$ cân ở $A$ (đường cao $AH$ đồng thời là phân giác) $\Rightarrow H$ là trung điểm $BM$.
$$HM = \frac{1}{2} BM = \frac{1}{4} BC.$$

$\triangle \text{ vuông } AHM = \triangle \text{ vuông } AKM \Rightarrow HM = MK$.

Vậy $MK = \dfrac{1}{4} BC$, hay $MK = \dfrac{1}{2} MC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd1-1.svg' | relative_url }}" alt="Hình minh họa Mục 1 Ví dụ 1 — Tam giác ABC với đường cao AH, trung tuyến AM và MK vuông góc AC">
  <figcaption>Mục 1 — Ví dụ 1</figcaption>
</figure>

Ta có $\triangle MKC$ là tam giác vuông có cạnh góc vuông bằng $\dfrac{1}{2}$ cạnh huyền $\Rightarrow \widehat{C} = 30^\circ$. Từ đó ta tính được $\widehat{A} = 90^\circ$; $\widehat{B} = 60^\circ$. $\triangle ABC$ đã cho có $3$ góc: $\widehat{A} = 90^\circ$; $\widehat{B} = 60^\circ$; $\widehat{C} = 30^\circ$.

### Ví dụ 2
Cho $\triangle ABC$, ở miền ngoài của tam giác ta vẽ các tam giác đều $ABE$ và $ACF$. $H$ là trực tâm $\triangle ABE$, $I$ là trung điểm $BC$. Tính các góc của $\triangle FIH$.

**Lời giải.** Trên tia đối của tia $IH$ ta lấy $H'$ sao cho $IH = IH'$. $\triangle IBH = \triangle ICH'$ (c.g.c) $\Rightarrow CH' = BH = HA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd1-2.svg' | relative_url }}" alt="Hình minh họa Mục 1 Ví dụ 2 — Tam giác ABC với các tam giác đều ABE, ACF, trực tâm H và điểm H'">
  <figcaption>Mục 1 — Ví dụ 2</figcaption>
</figure>

Ta có:
$$\widehat{C_1} = \widehat{HBI} = \widehat{B} + 30^\circ$$
$$\Rightarrow \widehat{FCH'} = 360^\circ - (\widehat{C_3} + \widehat{C_2} + \widehat{C_1}) = 360^\circ - (90^\circ + \widehat{B} + \widehat{C}) = 90^\circ + \widehat{A} \quad (\text{do } \widehat{A} + \widehat{B} + \widehat{C} = 180^\circ).$$

Do đó $\triangle AHF = \triangle CH'F$ (c.g.c) vì:
$$AF = CF; \quad CH' = AH; \quad \widehat{HAF} = 90^\circ + \widehat{A} = \widehat{H'CF} \Rightarrow FH = FH'.$$

Suy ra $\triangle FHH'$ cân ở $F$.

Mặt khác do $2$ tam giác bằng nhau nên $\widehat{F_1} = \widehat{F_2}$, mà $\widehat{AFC} = 60^\circ \Rightarrow \widehat{HFH'} = 60^\circ$, vậy $\triangle FHH'$ đều. Suy ra $\triangle HIF$ bằng nửa tam giác đều và có $\widehat{I} = 90^\circ$; $\widehat{H} = 60^\circ$; $\widehat{F} = 30^\circ$.

## 2. Tính số đo góc thông qua việc phát hiện ra tam giác vuông cân

### Ví dụ 1
Cho $\triangle ABC$ có $\widehat{B} = 45^\circ$, $\widehat{C} = 120^\circ$. Trên tia đối của tia $CB$ lấy điểm $D$ sao cho $CD = 2CB$. Tính $\widehat{ADB}$.

**Lời giải.** $\widehat{C_1}$ và $\widehat{C_2}$ là $2$ góc kề bù nên $\widehat{C_1} = 120^\circ \Rightarrow \widehat{C_2} = 60^\circ$. Vẽ $DH \perp AC$, ta có $\triangle$ vuông $HCD$ có $\widehat{D} = 30^\circ$, vậy:
$$CH = \frac{1}{2} CD; \quad BC = \frac{1}{2} CD$$
nên $\triangle CBH$ cân ở $C \Rightarrow \widehat{B_2} = 30^\circ$. Vậy $\triangle HBD$ cân ở $H$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd2-1.svg' | relative_url }}" alt="Hình minh họa Mục 2 Ví dụ 1 — Tam giác ABC có góc B bằng 45 độ, góc C bằng 120 độ, CD bằng 2CB">
  <figcaption>Mục 2 — Ví dụ 1</figcaption>
</figure>

Ta có $\widehat{B_1} = 15^\circ$ và $\widehat{A_1} = 15^\circ \Rightarrow \triangle HBA$ cân ở $H$. Vậy $\triangle HAD$ vuông cân ở $H$. Từ đó ta tính được $\widehat{ADB} = 45^\circ + 30^\circ = 75^\circ$.

### Ví dụ 2
Cho $\triangle ABC$ có đường cao $AH$, đường phân giác $BD$, $\widehat{AHD} = 45^\circ$. Tính $\widehat{ADB}$.

**Lời giải.** Vẽ $BK \perp AC$. Xét $\triangle ABH$ có $BD$ là đường phân giác trong; $HD$ là đường phân giác góc ngoài đỉnh $H \Rightarrow AD$ là đường phân giác góc ngoài đỉnh $A \Rightarrow \widehat{A_1} = \widehat{A_2}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd2-2.svg' | relative_url }}" alt="Hình minh họa Mục 2 Ví dụ 2 — Tam giác ABC với đường cao AH, phân giác BD và BK vuông góc AC">
  <figcaption>Mục 2 — Ví dụ 2</figcaption>
</figure>

Mà $\widehat{A_1} = \widehat{KBH}$ (góc có cạnh tương ứng vuông góc)
$$\Rightarrow \widehat{A_1} = \widehat{KDB} + \widehat{B_1} \quad (1).$$

*(Chú thích: cụ thể, từ $\triangle KBH$ và $\triangle KBD$ xét quan hệ góc trong hình vẽ ta thu được $\widehat{A_1} = \widehat{KBD} + \widehat{B_1}$.)*

$\widehat{A_2} = \widehat{KAB}$ (đối đỉnh), mà $\widehat{KAB} = \widehat{D_1} + \widehat{B_2}$ (góc ngoài của $\triangle ABD$ tại $A$)
$$\Rightarrow \widehat{A_2} = \widehat{D_1} + \widehat{B_2} \quad (2).$$

Vì $\widehat{A_1} = \widehat{A_2}$; $\widehat{B_1} = \widehat{B_2}$ nên từ $(1)$ và $(2) \Rightarrow \widehat{KBD} = \widehat{D_1} \Rightarrow \triangle KBD$ vuông cân tại $K$, vậy $\widehat{KDK} = \widehat{ADB} = 45^\circ$ *(tức $\widehat{KDB} = \widehat{ADB} = 45^\circ$)*.

## 3. Tính số đo góc thông qua việc phát hiện ra tam giác đều

### Ví dụ 1
Cho $\triangle ABC$ vuông ở $A$, $\widehat{B} = 75^\circ$. Trên tia đối của tia $AB$ lấy $H$ sao cho $BH = 2AC$. Tính $\widehat{BHC}$.

**Lời giải.** Trên cùng nửa mặt phẳng bờ $BC$ chứa đỉnh $A$ vẽ tam giác $EBC$ đều $\Rightarrow E \in$ miền trong $\triangle HBC$. Gọi $K$ là trung điểm của $BH$. Ta có $\widehat{KBE} = 75^\circ - 60^\circ = 15^\circ \Rightarrow \triangle ABC = \triangle KEB$ ($KB = AC$; $EB = BC$; $\widehat{KBE} = \widehat{ACB} = 15^\circ$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd3-1.svg' | relative_url }}" alt="Hình minh họa Mục 3 Ví dụ 1 — Tam giác ABC vuông ở A, góc B bằng 75 độ, tam giác đều EBC">
  <figcaption>Mục 3 — Ví dụ 1</figcaption>
</figure>

Suy ra $\widehat{EKB} = \widehat{BAC} = 90^\circ$. Mà $K$ là trung điểm $BH \Rightarrow \triangle EHB$ cân tại $E \Rightarrow \widehat{EBH} = \widehat{EHB} = 15^\circ$, vậy $\widehat{BEH} = 150^\circ$. Do đó $\widehat{CEH} = 150^\circ \Rightarrow \triangle EHC = \triangle EHB$ (c.g.c) ($EH$ chung; $\widehat{BEH} = \widehat{CEH} = 150^\circ$; $EB = EC$) $\Rightarrow \widehat{BHE} = \widehat{CHE} = 15^\circ$. Hay $\widehat{BHC} = 30^\circ$.

### Ví dụ 2
Cho $\triangle ABC$ vuông cân ở $A$. Điểm $E$ nằm trong tam giác sao cho $\widehat{EAC} = \widehat{ECA} = 15^\circ$. Tính $\widehat{AEB}$.

**Lời giải.** Trong $\triangle ABC$ lấy $K$ sao cho $\widehat{KBA} = \widehat{KAB} = 15^\circ \Rightarrow \triangle KAB = \triangle EAC$ (g.c.g) $\Rightarrow AK = AE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd3-2.svg' | relative_url }}" alt="Hình minh họa Mục 3 Ví dụ 2 — Tam giác ABC vuông cân ở A với điểm E và tam giác đều AKE">
  <figcaption>Mục 3 — Ví dụ 2</figcaption>
</figure>

Ta có $\widehat{KAE} = 90^\circ - 2 \cdot 15^\circ = 60^\circ$. Vậy $\triangle AKE$ đều.

Suy ra $\triangle BAK = \triangle BEK$ (c.g.c) $\Rightarrow \widehat{BEK} = \widehat{BAK} = 15^\circ \Rightarrow \widehat{BEA} = 75^\circ$.

## 4. Tính số đo góc thông qua việc phát hiện ra tam giác cân có $1$ góc đã biết số đo

### Ví dụ 1
Cho $\triangle ABC$ có $\widehat{A} = 50^\circ$, $\widehat{B} = 20^\circ$. Trên đường phân giác $BE$ của tam giác ta lấy $F$ sao cho $\widehat{FAB} = 20^\circ$. Gọi $I$ là trung điểm của $AF$, $EI$ cắt $AB$ tại $K$. Tính $\widehat{KCB}$.

**Lời giải.** $CK$ cắt $BE$ tại $M$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd4-1.svg' | relative_url }}" alt="Hình minh họa Mục 4 Ví dụ 1 — Tam giác ABC có góc A bằng 50 độ, góc B bằng 20 độ, phân giác BE">
  <figcaption>Mục 4 — Ví dụ 1</figcaption>
</figure>

$\widehat{F_2} = \widehat{A_1} + \widehat{B_1} = 30^\circ$ (góc ngoài của $\triangle FAB$).

$\widehat{A_2} = 30^\circ \Rightarrow \widehat{F_2} = \widehat{A_2} \Rightarrow \triangle EAF$ cân ở $E \Rightarrow \widehat{AEF} = 120^\circ$.

Trung tuyến $EI$ đồng thời là phân giác $\Rightarrow \widehat{E_1} = \widehat{E_2} = 60^\circ$ và từ đó $\Rightarrow \widehat{E_3} = 60^\circ$.

$\triangle BEK = \triangle BEC$ (g.c.g) ($EB$ chung, $\widehat{E_3} = \widehat{E_2} = 60^\circ$, $\widehat{B_1} = \widehat{B_2} = 10^\circ$) $\Rightarrow \triangle BCK$ cân tại $B$, góc ở đỉnh $\widehat{B} = 20^\circ$, vậy:
$$\widehat{CKB} = \frac{1}{2}(180^\circ - 20^\circ) = 80^\circ \quad (\text{và } \widehat{KCB} = 80^\circ).$$

### Ví dụ 2
Cho $\triangle ABC$ cân đỉnh $A$, $\widehat{A} = 80^\circ$. $I$ là điểm thuộc miền trong của tam giác thỏa mãn $\widehat{IBC} = 10^\circ$, $\widehat{ICB} = 20^\circ$. Tính $\widehat{AIB}$.

**Lời giải.** Đường cao $AH$ của $\triangle ABC$ cắt $BI$ tại $O$; vẽ $AK \perp BI$, $AK$ cắt $CI$ tại $J$. $\widehat{OBH} = \widehat{HAK} = 10^\circ$ (góc có cạnh tương ứng vuông góc).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/236/figures/fig-01-vd4-2.svg' | relative_url }}" alt="Hình minh họa Mục 4 Ví dụ 2 — Tam giác ABC cân tại A có góc A bằng 80 độ và điểm I bên trong">
  <figcaption>Mục 4 — Ví dụ 2</figcaption>
</figure>

$\widehat{HAC} = 40^\circ \Rightarrow \widehat{KAC} = 30^\circ \Rightarrow \widehat{ICA} = 30^\circ \Rightarrow \triangle JAC$ cân tại $J \Rightarrow JA = JC$ $(1)$.

$\triangle OBC$ cân tại $O$ ($OH$ vừa là đường cao, trung tuyến) $\Rightarrow \widehat{OBC} = \widehat{OCB} = 10^\circ \Rightarrow \widehat{OCA} = \widehat{OAC} = 40^\circ$. Vậy $\triangle OAC$ cân ở $O \Rightarrow OA = OC$ $(2)$.

Từ $(1)$ và $(2) \Rightarrow OJ$ là đường trung trực của $AC$ và cũng là phân giác $\widehat{AOC} \Rightarrow \widehat{AOJ} = \dfrac{1}{2} \cdot 100^\circ = 50^\circ$. $\widehat{IOC}$ là góc ngoài của $\triangle OBC$ tại $O \Rightarrow \widehat{IOC} = 20^\circ$. Vậy $\widehat{OIJ} = 30^\circ$. Do đó $\widehat{AOI} = 80^\circ$. Mà $\widehat{BIO}$ là góc ngoài của $\triangle IBC$ tại $I \Rightarrow \widehat{BIO} = 30^\circ$.

Suy ra $\triangle IOJ$ cân tại $J$. Mà $JK$ là đường cao $\Rightarrow JK$ là trung trực của $OI$. Hay $AK$ là trung trực của $OI$, ta có:
$$\triangle AOI \text{ cân tại } A \Rightarrow \widehat{AIB} = \widehat{AOI} = 80^\circ.$$

## Bài tập tự giải

Để kết thúc bài viết, tôi xin nêu ra một số bài toán để các bạn tự giải:

1. Cho $\triangle ABC$ nhọn, ở miền ngoài của tam giác ta vẽ các tam giác đều $ABC'$ và $ACB'$. $K$ và $L$ thứ tự là trung điểm của $C'A$ và $B'C$. $M \in$ cạnh $BC$ sao cho $BM = 3MC$. Tính các góc của $\triangle KLM$.
2. Cho $\triangle ABD$ và $\triangle CBD$ ($A$ và $C$ thuộc hai nửa mặt phẳng đối nhau bờ $BD$). Biết $\widehat{BAC} = 50^\circ$, $\widehat{ABD} = 60^\circ$, $\widehat{CBD} = 20^\circ$, $\widehat{CDB} = 30^\circ$. Tính $\widehat{DAC}$ và $\widehat{ADB}$.
3. Cho $\triangle ABC$ cân đỉnh $A$, $\widehat{A} = 20^\circ$. Các điểm $M, N$ thứ tự trên các cạnh $AB, AC$ sao cho $\widehat{BCM} = 50^\circ$, $\widehat{CBN} = 60^\circ$. Tính $\widehat{MNA}$.
