---
layout: thtt_article
title: "Từ \"đồng quy\" đến \"thẳng hàng\""
slug: "06-tu-dong-quy-den-thang-hang"
section: "Chuyên đề toán học"
author: "Nguyễn Cảnh Toàn"
issue: 253
month: "07"
year: 1998
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/253/06-tu-dong-quy-den-thang-hang/
---

Tạp chí THTT số 2 (212) năm 1995 và số 3 (237) năm 1997 đã thống nhất hai khái niệm *"đồng quy"* và *"không đồng quy"* (của ba đường thẳng đi qua ba đỉnh của một tam giác) bằng khái niệm *"$K$-cắt nhau"* (đồng quy là trường hợp đặc biệt khi $K = 1$) và cả bằng khái niệm *"cắt nhau-$m$"* (đồng quy là trường hợp đặc biệt khi $m = 0$). Đến đây, hẳn bạn nào có tư tưởng tiến công sẽ không chịu dừng lại. Bởi lẽ, khái niệm "đồng quy" thường đi đôi với khái niệm "thẳng hàng" (của ba điểm nằm trên các cạnh — hoặc cạnh kéo dài — của một tam giác). Dĩ nhiên, ta nghĩ đến mở rộng khái niệm "thẳng hàng" để làm sao thống nhất được hai khái niệm "thẳng hàng" và "không thẳng hàng". Khái niệm *"cắt nhau-$m$"* gợi cho ta định nghĩa sau đây:

## I. Khái niệm "$n$-gãy khúc"

**Định nghĩa.** Ba điểm $D, E, F$ theo thứ tự nằm trên ba đường thẳng $BC, CA, AB$ tạo nên tam giác $ABC$ sẽ gọi là *"$n$-gãy khúc"*, nếu tỉ lệ diện tích (đại số) của hai tam giác $DEF$ và $ABC$ bằng $n$.

Điều kiện cần và đủ để $D, E, F$ thẳng hàng là $n = 0$. Vậy "thẳng hàng" là "$0$-gãy khúc".

Ta hãy tính $n$ theo các tỉ lệ $K_1, K_2, K_3$ (theo đó các điểm $D, E, F$ chia các cạnh $BC, CA, AB$). Để tính $n$, xin nhắc lại: diện tích đại số của một tam giác $ABC$ (kí hiệu là $ABC$, các chữ $A, B, C$ lấy theo thứ tự đó) là một số có giá trị tuyệt đối bằng diện tích của tam giác đó và có dấu $+$ hay $-$ tùy theo khi đi trên chu vi của tam giác $ABC$ theo thứ tự $A, B, C$, ta đi ngược hay thuận chiều kim đồng hồ. Như vậy diện tích đại số đổi dấu khi ta hoán vị hai đỉnh và không đổi khi ta hoán vị vòng quanh các đỉnh.

**Bổ đề.** Nếu $L, M, N$ là ba điểm thẳng hàng và $P$ là một điểm ở ngoài đường thẳng $LMN$ thì ta có:
$$PLM = PLN + PNM.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-06-hinh-1.svg' | relative_url }}" alt="Hình 1: Tam giác PLN với điểm M trên đường thẳng LN và đường cao h">
  <figcaption>Hình 1</figcaption>
</figure>

**Chứng minh.** Gọi $h$ là khoảng cách từ $P$ đến đường thẳng $LMN$. Nếu đường thẳng $LMN$ được định hướng từ trái sang phải (h.1) thì:
$$PLM = \frac{1}{2} h\cdot \overline{LM} = \frac{1}{2} h(\overline{LN} + \overline{NM}) = \frac{1}{2} h\cdot\overline{LN} + \frac{1}{2} h\cdot\overline{NM} = PLN + PNM.$$

Dưới đây ta sẽ dùng bổ đề trên để tính $n$ (chú ý rằng khi có ba tam giác tạo nên bởi ba điểm thẳng hàng và một điểm thứ tư không thẳng hàng với ba điểm trên, thì ta sẽ cố đưa đỉnh này lên vị trí đầu bằng hoán vị vòng quanh):
$$\begin{aligned} ABC &= ABD + ADC = DAB + DCA, & (1) \\ DAB &= DAF + DFB, & (2) \\ DCA &= DCE + DEA. & (3) \end{aligned}$$

Gọi $H$ *(trong các đẳng thức dưới đây kí hiệu là $P$)* là giao điểm của $AD$ và $FE$:
$$\begin{aligned} DAF &= FDA = FDP + FPA, & (4) \\ DEA &= EAD = EAP + EPD. & (5) \end{aligned}$$

Vậy:
$$\begin{aligned} ABC &= (FDP + FPA) + DFB + DCE + (EAP + EPD) \\ &= DFB + DCE + (AFP + APE) + (DEP + DPF) \\ &= DFB + EDC + AFE + DEF. \end{aligned}$$

Nếu ta chọn diện tích $ABC$ (ta có thể sắp xếp theo thứ tự $A, B, C$ để $ABC > 0$) làm diện tích đơn vị thì $n$ bằng diện tích $DEF$:
$$n = DEF = 1 - FEA - DFB - EDC.$$

Ta tính:
$$FEA = \frac{\overline{AF}}{\overline{AB}} \cdot \frac{\overline{AE}}{\overline{AC}} = \frac{\overline{AF}}{\overline{AF} + \overline{FB}} \cdot \frac{\overline{AE}}{\overline{AE} + \overline{EC}} = \frac{1}{1 - \dfrac{1}{K_3}} \cdot \frac{1}{1 - K_2} = \frac{-K_3}{(1 - K_2)(1 - K_3)}.$$

Hoán vị vòng quanh $(ABC), (DEF), (123)$, ta có:
$$DFB = \frac{-K_1}{(1 - K_3)(1 - K_1)}, \qquad EDC = \frac{-K_2}{(1 - K_1)(1 - K_2)}.$$

Vậy:
$$n = 1 + \frac{K_3}{(1 - K_2)(1 - K_3)} + \frac{K_1}{(1 - K_3)(1 - K_1)} + \frac{K_2}{(1 - K_1)(1 - K_2)},$$
$$n = \frac{1 - K_1 K_2 K_3}{(1 - K_1)(1 - K_2)(1 - K_3)}.$$

**Chú ý:**
- $n = 0 \iff K_1 K_2 K_3 = 1$ và ta có định lí Mênêlauýt.
- $n = \infty$ khi một trong các tỉ số $K_1, K_2, K_3$ bằng $1$, tức thì khi một trong ba điểm $D, E, F$ chạy ra xa vô tận. Nếu cả $D, E, F$ đều ra xa vô tận thì $D, E, F$ vẫn có thể xem là thẳng hàng trên đường thẳng xa vô tận, tương giao của mặt phẳng tờ giấy với một mặt phẳng nào đó song song với mặt phẳng tờ giấy. Khi đó $n$ có dạng $\dfrac{0}{0}$.

## II. Khái niệm "sắp hàng-$p$"

Khái niệm "cắt nhau-$m$" gợi cho ta khái niệm "$n$-gãy khúc". Vậy khái niệm "$K$-cắt nhau" gợi cho ta cái gì? Bắt chước khái niệm "$K$-cắt nhau", ta sẽ xét tỉ số kép tạo nên tại một trong ba chùm đường thẳng có tâm là $D, E, F$ bởi bốn đường thẳng lấy theo thứ tự sau đây:

- đường thẳng nối tâm của chùm với đỉnh đối diện;
- đường thẳng chứa cạnh trên đó có tâm của chùm;
- hai đường thẳng nối tâm của chùm đang xét với hai tâm chùm còn lại, lấy theo thứ tự vòng quanh.

Chẳng hạn, nếu xét ở chùm tâm $D$, thì đó là tỉ số kép của chùm bốn đường thẳng $DA, DB, DE, DF$ (h.2). Ta cắt chùm này bằng đường thẳng $EF$; thế thì tỉ số kép phải tính là tỉ số kép của bốn điểm $H, G, E, F$ ($G$ là giao điểm của $EF$ và $BC$). Tỉ số kép của bốn điểm này lại bằng tỉ số kép của bốn điểm $(D, G, C, B)$. Mà:
$$(DGCB) = (BCGD) = \frac{\overline{GB}}{\overline{GC}} : \frac{\overline{DB}}{\overline{DC}} = \frac{\overline{GB}}{\overline{GC}} : K_1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/253/figures/fig-06-hinh-2.svg' | relative_url }}" alt="Hình 2: Chùm đường thẳng tại D cắt bởi đường thẳng EF tại H, G, E, F">
  <figcaption>Hình 2</figcaption>
</figure>

Theo định lí Mênêlauýt thì $\dfrac{\overline{GB}}{\overline{GC}} \cdot \dfrac{\overline{EC}}{\overline{EA}} \cdot \dfrac{\overline{FA}}{\overline{FB}} = 1$.

Vậy $\dfrac{\overline{GB}}{\overline{GC}} = \dfrac{1}{K_2 K_3}$ và tỉ số kép phải tìm bằng:
$$\frac{1}{K_1 K_2 K_3} = -\frac{1}{K}$$
không thay đổi khi ta hoán vị vòng quanh $(ABC), (DEF), (123)$, điều mà ta có thể dự đoán trước. Nếu gọi tỉ số kép đó bằng $p$ thì ta có định nghĩa:

**Định nghĩa.** Ba điểm $D, E, F$ nằm trên ba cạnh (hay cạnh kéo dài) $BC, CA, AB$ của tam giác $ABC$ sẽ gọi là *"sắp hàng-$p$"* nếu ba tỉ số kép bằng nhau sau đây có giá trị $p$:
$$(DA, DB, DE, DF) = (EB, EC, EP, ED) = (FC, FA, FD, FE) = p.$$

Theo định nghĩa này thì "thẳng hàng" là "sắp hàng-$1$".

Ta có định lí:

**Định lí.** Điều kiện cần và đủ để ba đường thẳng (đi qua ba đỉnh của một tam giác) *"$K$-cắt nhau"* là chân của chúng *"sắp hàng-$p$"* với $p = -\dfrac{1}{K}$.
