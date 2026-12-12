---
layout: thtt_article
title: "Một cách tìm quỹ tích tâm đường tròn ngoại tiếp tam giác"
slug: "03-mot-cach-tim-quy-tich-tam-duong-tron-ngoai-tiep-tam-giac"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Tấn (GV TP Hồ Chí Minh)"
issue: 332
month: "02"
year: 2005
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/332/03-mot-cach-tim-quy-tich-tam-duong-tron-ngoai-tiep-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Quỹ tích (tập hợp điểm) là một vấn đề thường gặp trong các đề thi chọn học sinh giỏi toán THCS ở các cấp quận (huyện), thành phố (tỉnh), thi tuyển vào lớp 10 ở các trường chuyên, trường năng khiếu. Xin trình bày một số kinh nghiệm cho phép rút ngắn thời gian xác định phương hướng giải bài toán tìm quỹ tích tâm đường tròn ngoại tiếp tam giác khi đường tròn đang xét đi qua một điểm cố định $A$ nào đó.

Khi vẽ hai đường tròn cần xét, xảy ra một trong hai trường hợp:

1) Nếu hai đường tròn này tiếp xúc nhau tại $A$ thì tâm đường tròn cần xét nằm trên đường thẳng cố định qua $A$ và vuông góc với tiếp tuyến chung.
2) Nếu hai đường tròn này cắt nhau tại hai điểm $A$ và $B$ (với $B$ khác $A$), ta sẽ chỉ ra điểm $B$ này cố định và lúc đó tâm đường tròn cần xét nằm trên đường trung trực của đoạn thẳng $AB$.

Chúng ta sẽ thấy rõ điều nói trên qua các ví dụ dưới đây.

### Bài toán 1

*Cho nửa đường tròn tâm $O$ đường kính $AB$. Gọi $C$ là điểm chính giữa cung $AB$. Lấy điểm $M$ (khác $C$) trên cung $BC$, $AM$ cắt $CO$ tại $N$. Tìm quỹ tích tâm $I$ của đường tròn ngoại tiếp tam giác $CMN$ khi $M$ di động trên cung nhỏ $BC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Quỹ tích tâm I của đường tròn ngoại tiếp tam giác CMN">
  <figcaption>Hình 1</figcaption>
</figure>

**Tìm kiếm lời giải.** Nhận ra $C$ là điểm cố định thuộc đường tròn tâm $I$. Vẽ thêm một đường tròn ngoại tiếp $\triangle COB$ (lấy điểm $M$ trùng với $B$). Hai đường tròn này tiếp xúc với nhau tại điểm $C$ nên ta phán đoán rằng điểm $I$ chạy trên đường thẳng $CB$ là đường vuông góc với tiếp tuyến chung (h. 1).

**Hướng dẫn giải.** Ta có $\widehat{AMC} = 45^\circ$ nên góc ở tâm $\widehat{NIC} = 90^\circ$, mà $\triangle NIC$ cân tại $I$ nên $\widehat{NCI} = 45^\circ$, suy ra điểm $I$ nằm trên đoạn thẳng $CB$.

**Kết luận.** Bạn đọc tự chứng minh phần đảo để khẳng định rằng quỹ tích tâm $I$ là đoạn thẳng $CP$ không kể điểm $C$, trong đó $P$ là trung điểm của $CB$.

### Bài toán 2

*Cho tam giác $ABC$ vuông cân tại $A$ nội tiếp đường tròn tâm $O$. Lấy điểm $M$ (khác $C$) trên cung nhỏ $AC$. Đường thẳng $AM$ cắt đường thẳng $BC$ tại điểm $D$. Tìm quỹ tích tâm $I$ của đường tròn ngoại tiếp $\triangle CMD$ khi $M$ di động trên cung nhỏ $AC$ (Bài trong đề thi vào lớp 10 trường THPT Lê Hồng Phong, TP Hồ Chí Minh năm 1991).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Quỹ tích tâm I của đường tròn ngoại tiếp tam giác CMD">
  <figcaption>Hình 2</figcaption>
</figure>

**Tìm kiếm lời giải.** Nhận thấy $C$ là điểm cố định thuộc đường tròn tâm $I$. Vẽ thêm một đường tròn ngoại tiếp $\triangle CM'D'$ ta thấy hai đường tròn này tiếp xúc với nhau tại điểm $C$ có tiếp tuyến chung $AC$ (h. 2). Từ đó có thể phán đoán rằng điểm $I$ chạy trên đường thẳng vuông góc với $AC$.

**Hướng dẫn giải.** Ta thấy $\widehat{CMD} = \widehat{ABC} = 45^\circ$ nên góc ở tâm $\widehat{CID} = 90^\circ$ mà $\triangle CID$ cân tại $I$ nên $\widehat{DCI} = 45^\circ$, suy ra $\widehat{ACI} = 90^\circ$, nghĩa là tâm $I$ nằm trên tia $CI$ vuông góc với $AC$.

**Kết luận.** Bạn đọc hãy tự chứng minh phần đảo để khẳng định rằng quỹ tích tâm $I$ là tia $CI$ vuông góc với $AC$, trừ điểm $C$, mà tia $CI$ và điểm $A$ nằm cùng phía đối với đường thẳng $BC$.

### Bài toán 3

*Cho điểm $A$ cố định nằm ngoài đường tròn tâm $O$ bán kính $R$. Qua $A$ vẽ cát tuyến không đi qua tâm cắt đường tròn tại $B$ và $C$. Tìm quỹ tích tâm $I$ của đường tròn ngoại tiếp tam giác $OBC$ khi cát tuyến $BC$ thay đổi. (Bài trong đề thi chọn HS giỏi THCS Quận Tân Bình TP Hồ Chí Minh năm 2004).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Quỹ tích tâm I của đường tròn ngoại tiếp tam giác OBC">
  <figcaption>Hình 3</figcaption>
</figure>

**Tìm kiếm lời giải.** Nhận thấy $O$ là điểm cố định thuộc đường tròn tâm $I$. Vẽ đường tròn khác ngoại tiếp $\triangle OB'C'$ ta thấy hai đường tròn này cắt nhau tại hai điểm $O$ và $D$; đường thẳng $AO$ cắt đường tròn $(O)$ tại $M$ và $N$ (h. 3). Ta cần chỉ ra điểm $D$ là cố định.

**Hướng dẫn giải.** Giả sử $B$ nằm giữa $A$ và $C$, $M$ nằm giữa $A$ và $N$. Từ các tam giác $\triangle AMC$ và $\triangle ABN$ đồng dạng suy ra $AB \cdot AC = AM \cdot AN$, từ các tam giác $\triangle ABO$ và $\triangle ADC$ đồng dạng suy ra $AB \cdot AC = AD \cdot AO$. Từ đó có $AD \cdot AO = AM \cdot AN = AO^2 - R^2$ do đó $D$ là điểm cố định trên đường thẳng $AO$ và tâm $I$ nằm trên đường trung trực của đoạn thẳng $OD$.

**Kết luận.** Các bạn tự chứng minh phần đảo để khẳng định rằng quỹ tích tâm $I$ là đường trung trực của đoạn thẳng $OD$, trừ đoạn thẳng $EF$, trong đó $E, F$ lần lượt là tâm các đường tròn qua $O$ và tiếp xúc với đường tròn tâm $O$ tại $P, Q$ sao cho $AP, AQ$ là tiếp tuyến của đường tròn tâm $O$.

### Bài toán 4

*Cho tam giác $ABC$ với $AB = AC$. Lấy các điểm $M, N$ lần lượt trên cạnh $AB, AC$ sao cho $AM = CN$. Tìm quỹ tích tâm $I$ của đường tròn ngoại tiếp $\triangle AMN$ khi $M, N$ di động trên $AB, AC$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/thcs-hinh-4.svg' | relative_url }}" alt="Hình 4 — Quỹ tích tâm I của đường tròn ngoại tiếp tam giác AMN">
  <figcaption>Hình 4</figcaption>
</figure>

**Tìm kiếm lời giải.** Nhận thấy $A$ là điểm cố định thuộc đường tròn tâm $I$. Vẽ đường tròn ngoại tiếp $\triangle AM'N'$ ta thấy hai đường tròn này cắt nhau tại hai điểm $A$ và $D$ (h. 4). Ta cần chỉ ra điểm $D$ là cố định.

**Hướng dẫn giải.** Gọi $D$ là giao điểm của đường cao $AH$ với đường tròn ngoại tiếp $\triangle AMN$. Ta thấy $\widehat{AMD} = \widehat{CND}$ (1). Mặt khác $\widehat{DMN} = \widehat{DAN} = \widehat{DAM} = \widehat{DNM}$ nên $\triangle DMN$ cân, suy ra $DM = DN$ (2). Từ (1), (2) và $AM = CN$ có $\triangle AMD = \triangle CND$, do đó $AD = CD$, suy ra $D$ là tâm đường tròn ngoại tiếp $\triangle ABC$, nghĩa là điểm $D$ cố định. Vậy tâm $I$ nằm trên đường trung trực của đoạn thẳng $AD$.

**Kết luận.** Các bạn tự chứng minh phần đảo để khẳng định rằng quỹ tích tâm $I$ là đoạn thẳng $EF$, không kể $E, F$ sao cho $EF \perp AD$ tại trung điểm của $AD$.

### Bài tập tự luyện

Các bạn hãy thử sử dụng phương pháp vừa nêu ra để giải các bài tập sau:

- **Bài 1.** Cho đường tròn $(O)$, $A$ là điểm cố định nằm ngoài đường tròn $(O)$. $BOC$ là đường kính quay quanh $O$. Tìm quỹ tích tâm $I$ đường tròn ngoại tiếp tam giác $ABC$.
- **Bài 2.** Cho hình thang cân $ABCD$ nội tiếp đường tròn $(O, R)$ ($AB \parallel CD, AB < CD$). $M$ là điểm di động trên cung $AB$ của $(O)$. $MD$ cắt $AB$ tại $E$. Tìm quỹ tích tâm $K$ đường tròn ngoại tiếp tam giác $MCE$.
- **Bài 3.** Cho tam giác $ABC$ vuông tại $A$, $D$ là điểm chuyển động trên đoạn thẳng $AB$. Trên tia $BC$ lấy điểm $E$ sao cho $BE = BD$. Đường thẳng vuông góc với $ED$ tại $E$ cắt đường thẳng $AC$ tại $F$. Tìm quỹ tích tâm $J$ đường tròn ngoại tiếp tam giác $AEF$.
