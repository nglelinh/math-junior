---
layout: thtt_article
title: "Giải đáp Đố vui: Các tam giác vuông cạnh hữu tỉ"
slug: "10-giai-dap-do-vui-cac-tam-giac-vuong-canh-huu-ti"
section: "Giải đáp Đố vui"
author: "Việt Hải (Hà Nội)"
issue: 547
month: 1
year: 2023
magazine_pages: "41–42"
pages: "41–42"
lang: vi
permalink: /thtt/547/10-giai-dap-do-vui-cac-tam-giac-vuong-canh-huu-ti/
---

**Đề bài.** *Cho hình vuông $ABCD$ với cạnh $AB = 5\text{ cm}$. Dựng đường tròn tâm $C$ bán kính $r = CD$ với đường kính $DE$ như ở hình 1. Đoạn thẳng $AE$ cắt đường tròn tại điểm $P$. Từ điểm $P$ kẻ đường thẳng $PQ$ song song với $CD$ và cắt đường tròn tại điểm $Q$. Dựng hình chữ nhật $PQMN$ với các đỉnh nằm trên đường tròn. Đoạn thẳng $AQ$ cắt đường tròn tại điểm $G$, đoạn thẳng $AM$ cắt đường tròn tại điểm $H$, đoạn thẳng $AN$ cắt đường tròn tại điểm $K$. Hãy chứng minh rằng mỗi điểm $P, G, K, H$ là đỉnh của tam giác vuông với cạnh huyền tương ứng là $CP, CG, CK, CH$ và số đo các cạnh tam giác vuông là số hữu tỉ.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-10-1.svg' | relative_url }}" alt="Hình 1: Hình vuông ABCD và đường tròn tâm C bán kính r = CD">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Giả sử hai đoạn thẳng $CD$ và $PN$ cắt nhau tại điểm $J$, tia $MQ$ cắt tia $AB$ tại điểm $S$, đường thẳng đi qua $G$ và song song với $BC$, lần lượt cắt $AB$ và $DC$ tại điểm $F$ và điểm $T$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/547/figures/fig-10-2.svg' | relative_url }}" alt="Hình 2: Các điểm phụ J, S, F, T trong lời giải Đố vui">
  <figcaption>Hình 2</figcaption>
</figure>

**Nhận xét:** *Từ điểm $A$ nằm ngoài đường tròn tâm $C$ vẽ cát tuyến $AG$ cắt đường tròn tại hai điểm $G$ và $Q$ thì $AG\cdot AQ = AB^2$, trong đó $AB$ là tiếp tuyến của đường tròn với tiếp điểm $B$.*

*Hướng dẫn chứng minh:* Hai tam giác $AGB$ và $ABQ$ đồng dạng với nhau do có góc $A$ chung và góc $\widehat{ABG} = \widehat{GQB}$, do đó $\dfrac{AG}{AB} = \dfrac{AB}{AQ}$, suy ra $AG\cdot AQ = AB^2$.

Giả thiết của bài toán là $AB = 5\text{ cm}$.

1) Ta sẽ chứng minh rằng tam giác vuông $PCJ$ có số đo các đoạn thẳng $PJ$ và $CJ$ là số hữu tỉ. Theo định lí Pythagoras có:
$$AE^2 = AD^2 + DE^2 = 5^2 + 10^2 = 125\text{ (cm}^2\text{)}.$$
Từ nhận xét trên đối với cát tuyến $APE$ có $AP\cdot AE = AB^2 = 25\text{ (cm}^2\text{)}$, nên $\dfrac{AP}{AE} = \dfrac{AP\cdot AE}{AE^2} = \dfrac{25}{125} = \dfrac{1}{5}$.

Hai tam giác $ADE$ và $PJE$ đồng dạng (g.g) nên $\dfrac{JE}{PE} = \dfrac{DE}{AE}$, do đó $\dfrac{DJ}{DE} = \dfrac{AP}{AE} = \dfrac{1}{5}$. Từ đó $DJ = \dfrac{DE}{5} = 2\text{ (cm)}$, suy ra $CJ = 3\text{ (cm)}$ và $EJ = 8\text{ (cm)}$. Lại có $\dfrac{PJ}{AD} = \dfrac{EJ}{ED} = \dfrac{8}{10}$ nên $PJ = 4\text{ (cm)}$.

2) Ta sẽ chứng minh rằng tam giác vuông $GCT$ có số đo các đoạn thẳng $GT$ và $CT$ là số hữu tỉ. Từ câu 1) dễ thấy $QS = 1\text{ (cm)}$ và $AS = PQ + DJ = 8\text{ (cm)}$. Theo định lí Pythagoras có $AQ^2 = AS^2 + SQ^2 = 8^2 + 1^2 = 65\text{ (cm}^2\text{)}$. Từ nhận xét trên đối với cát tuyến $AGQ$ có $AG\cdot AQ = AB^2 = 25\text{ (cm}^2\text{)}$, nên $\dfrac{AG}{AQ} = \dfrac{25}{65} = \dfrac{5}{13}$.

Hai tam giác $AGF$ và $AQS$ đồng dạng (g.g) nên $\dfrac{FG}{SQ} = \dfrac{AG}{AQ} = \dfrac{5}{13} \Rightarrow FG = \dfrac{5}{13}\text{ (cm)}$, suy ra $GT = 5 - \dfrac{5}{13} = \dfrac{60}{13}\text{ (cm)}$. Từ $\dfrac{AF}{AS} = \dfrac{AG}{AQ} = \dfrac{5}{13}$ có $CT = 5 - AF = 5 - \dfrac{40}{13} = \dfrac{25}{13}\text{ (cm)}$.

3) Lập luận tương tự trên ta có:
- Tam giác vuông cạnh huyền $CK$ có số đo các cạnh góc vuông là các số hữu tỉ $\dfrac{40}{17}\text{ (cm)}$ và $\dfrac{75}{17}\text{ (cm)}$.
- Tam giác vuông cạnh huyền $CH$ có số đo các cạnh góc vuông là các số hữu tỉ $\dfrac{100}{29}\text{ (cm)}$ và $\dfrac{105}{29}\text{ (cm)}$.

Nếu tiếp tục thực hiện dựng hình chữ nhật có các cạnh song song với $AB$ và $AD$ tương ứng từ đỉnh $G$, đỉnh $K$, đỉnh $H$ rồi nối điểm $A$ đến các đỉnh của các hình chữ nhật vừa dựng thì các đường thẳng vừa nối cắt cung tròn $BD$ tại các điểm sẽ là đỉnh của các tam giác vuông (với đỉnh thứ hai là $C$, cạnh huyền là bán kính $r$) mà có độ dài các cạnh góc vuông là các số hữu tỉ.

Tổng quát, ta chứng minh được: Trong hệ tọa độ $(AD; AB)$ nếu điểm $P$ có hoành độ, tung độ là các số hữu tỉ thì theo cách dựng hình như trên, các điểm $G, K, H$ cũng có hoành độ, tung độ là các số hữu tỉ.

*Hoan nghênh bạn Nguyễn Hùng Cường (xã Nhơn Mỹ, TX. An Nhơn, Bình Định) đã dùng phương pháp tọa độ với $C(0; 0),\ A(-5; -5),\ B(-5; 0)$ giải bài toán rất gọn.*
