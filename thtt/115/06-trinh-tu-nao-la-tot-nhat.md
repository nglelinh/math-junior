---
layout: thtt_article
title: "Trình tự nào là tốt nhất (Tiếp theo và hết)"
slug: "06-trinh-tu-nao-la-tot-nhat"
section: "Toán học và đời sống"
author: "Vũ Quang"
issue: 115
month: "9"
year: 1980
magazine_pages: "14–16"
lang: vi
permalink: /thtt/115/06-trinh-tu-nao-la-tot-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
</figure>

Trong phần trước đã xét một lớp bài toán lập kế hoạch lịch – bài toán Johnson và nêu cách giải trong trường hợp $2$ máy. Phần này sẽ xét bài toán Johnson trong trường hợp $3$ máy và bài toán Johnson mở rộng.

## Bài toán $m$ chi tiết gia công trên $3$ máy

Khi có nhiều chi tiết phải gia công trên $3$ máy $A, B, C$ (theo đúng thứ tự $A, B, C$) cũng có thể dùng phương pháp giải nêu ở phần trước để tính toán cho một số trường hợp đặc biệt, cụ thể là trường hợp có cả hai điều kiện hoặc có một trong hai điều kiện dưới đây:

1) Thời gian nhỏ nhất của các chi tiết gia công trên máy $A$ lớn hơn hay bằng thời gian lớn nhất của các chi tiết gia công trên máy $B$.

2) Thời gian nhỏ nhất của các chi tiết gia công trên máy $C$ lớn hơn hay bằng thời gian lớn nhất của các chi tiết gia công trên máy $B$.

Trong trường hợp này, ta quy bài toán ban đầu (nhiều chi tiết gia công trên $3$ máy) về bài toán phụ (nhiều chi tiết gia công trên $2$ máy) để có thể giải bằng phương pháp đối với $2$ máy. Hai máy «mới» sẽ được ký hiệu là $G$ và $H$ và xác định thời gian gia công các chi tiết trên $2$ máy này như sau:

1) Thời gian gia công mỗi chi tiết trên máy $G$ bằng tổng các thời gian gia công chi tiết đó trên máy $A$ và $B$.

2) Thời gian gia công mỗi chi tiết trên máy $H$ bằng tổng các thời gian gia công chi tiết đó trên máy $B$ và $C$.

Như vậy, ta được bài toán phụ: mỗi chi tiết chỉ trải qua $2$ máy $G$ và $H$ theo thứ tự qua $G$ trước $H$ sau. Giải bài toán này ta được trình tự tốt nhất đối với $2$ máy $G$ và $H$. Trình tự đó cũng tốt nhất đối với cả $3$ máy $A, B, C$ của bài toán ban đầu.

**Ví dụ.** Một tổ sản xuất nhận làm $5$ công việc: I, II, III, IV, V. Mỗi công việc đều phải trải qua $3$ máy $A, B, C$ (theo đúng thứ tự $A, B, C$) mới hoàn thành. Thời gian làm các công việc trên mỗi máy được ghi trong bảng thời gian sau đây (đơn vị: giờ).

| Máy \ Công việc | I | II | III | IV | V | Cộng |
|---|---:|---:|---:|---:|---:|---:|
| $A$ | 0,5 | 3 | 2 | 2,5 | 2 | 10 giờ |
| $B$ | 1,5 | 2 | 1,5 | 1 | 2 | 8 giờ |
| $C$ | 3,5 | 3 | 2,5 | 2 | 3 | 14 giờ |

Hãy sắp xếp trình tự làm việc trên mỗi máy để thời gian hoàn thành $T$ (kể từ lúc máy $A$ bắt đầu làm công việc đầu tiên cho đến khi máy $C$ hoàn thành công việc cuối cùng) là ngắn nhất.

Trong ví dụ này, số nhỏ nhất trong dòng $A$ là $0{,}5$, số lớn nhất trong dòng $B$ là $2$, số nhỏ nhất trong dòng $C$ là $2$. Như vậy, ta có điều kiện thứ hai: số nhỏ nhất trong dòng $C$ lớn hơn hay bằng số lớn nhất trong dòng $B$ (ở đây $2 = 2$). Theo quy tắc đã nêu ở trên, ta đưa về bài toán phụ: tìm trình tự tốt nhất cho $5$ công việc trên $2$ máy mới $G$ và $H$, với bảng thời gian như sau:

| Máy \ Công việc | I | II | III | IV | V |
|---|---:|---:|---:|---:|---:|
| $G$ | 2 | 5 | 3,5 | 3,5 | 4 |
| $H$ | 5 | 5 | 4 | 3 | 5 |

Đây là trường hợp nhiều công việc phải trải qua $2$ máy. Giải bài toán này theo phương pháp đã trình bày ở bài trước, ta được trình tự tốt nhất đối với $2$ máy mới $G$ và $H$ là: **I, III, V, II, IV**.

Và đây cũng là trình tự tốt nhất đối với cả $3$ máy $A, B, C$ của bài toán ban đầu; thời gian ứng với trình tự này được tính theo bảng sau:

| Công việc | Máy $A$ (Vào) | Máy $A$ (Ra) | Máy $B$ (Vào) | Máy $B$ (Ra) | Máy $C$ (Vào) | Máy $C$ (Ra) |
|---|---:|---:|---:|---:|---:|---:|
| I | 0 | 0g30 | 0g30 | 2g00 | 2g00 | 5g30 |
| III | 0g30 | 2,30 | 2,30 | 4,00 | 5,30 | 8,00 |
| V | 2,30 | 4,30 | 4,30 | 6,30 | 8,00 | 11,00 |
| II | 4,30 | 7,30 | 7,30 | 9,30 | 11,00 | 14,00 |
| IV | 7,30 | 10,30 | 10,00 | 11,00 | 14,00 | 16,00 |

Như vậy, thời gian $T$ ngắn nhất để hoàn thành cả $5$ công việc là $16$ giờ. Giờ chết đối với máy $A$ là $6$ giờ, đối với máy $B$ là $8$ giờ, đối với máy $C$ là $2$ giờ.

## Bài toán Johnson mở rộng

Bây giờ ta xét một mở rộng của bài toán Johnson.

Cần sản xuất (hay hoàn thành) $m$ chi tiết (hay công việc) bằng $n$ máy, mỗi chi tiết đều trải qua gia công trên một số hoặc tất cả các máy đó, nhưng không nhất thiết theo cùng một trình tự, nghĩa là mỗi chi tiết $i$ có một trình tự riêng $\partial_i = \{i_1, i_2, \dots, i_{p(i)}\} \subseteq \{1, 2, \dots, n\}$, $i_j \ne i_k$ với $j \ne k$ (chi tiết $i$ cần gia công trên $p(i)$ máy, bắt đầu là máy $i_1$, rồi máy $i_2$ và cuối cùng là máy $i_{p(i)}$). Cho biết thời gian $t_{ij} > 0$ ($i = 1 \div m,\ j = 1 \div p(i)$) cần thiết để gia công chi tiết $i$ trên máy $i_j$. Hãy xác định trình tự gia công các chi tiết trên mỗi máy (chi tiết nào làm trước, chi tiết nào làm sau) để cho thời hạn hoàn thành toàn bộ việc sản xuất các chi tiết là nhỏ nhất, với điều kiện là:

- Đối với mỗi chi tiết $i$ thì việc gia công trên máy $i_j$ chỉ có thể được bắt đầu sau khi chi tiết đó đã được gia công xong trên $i_{j-1}$.
- Trên mỗi máy cùng một lúc chỉ có thể gia công nhiều nhất là một chi tiết, khi máy đã gia công chi tiết nào thì phải làm xong chi tiết đó mới được chuyển sang gia công chi tiết khác.

Bài toán mở rộng này chỉ khác bài toán cũ ở chỗ: trình tự gia công mỗi chi tiết trên các máy linh hoạt hơn (không nhất thiết phải qua tất cả các máy và theo đúng thứ tự $1, 2, \dots, n$), nhờ đó có thể bao quát được nhiều tình huống thực tế hơn và do đó có phạm vi ứng dụng rộng hơn. Tất nhiên cách giải quyết phải phức tạp hơn. Tuy vậy, cũng như trước đây, trong trường hợp có $2$ máy ($n = 2$), có thể giải bài toán mở rộng này một cách dễ dàng nhờ dùng thuật toán Johnson đã trình bày ở bài trước.

Trong trường hợp $n = 2$ có thể phát biểu lại bài toán mở rộng dưới dạng cụ thể hơn: Giả sử có $2$ máy $A$ và $B$ dùng để gia công hay làm $m$ chi tiết (hay công việc). Các chi tiết được chia làm $4$ nhóm:

a) Nhóm $\{A\}$ gồm các chi tiết chỉ cần làm trên máy $A$;

b) Nhóm $\{B\}$ gồm các chi tiết chỉ cần làm trên máy $B$;

c) Nhóm $\{AB\}$ gồm các chi tiết cần làm trên máy $A$ trước, máy $B$ sau;

d) Nhóm $\{BA\}$ gồm các chi tiết cần làm trên máy $B$ trước, trên máy $A$ sau.

Cho biết $a_i \ge 0$ là thời gian cần để gia công các chi tiết trên máy $A$, $b_i \ge 0$ là thời gian cần để gia công các chi tiết trên máy $B$. (Chi tiết nào không cần gia công trên máy $A$ (máy $B$) thì $a_i = 0$ ($b_i = 0$)). Hãy tìm trình tự tốt nhất gia công các chi tiết.

Để giải bài toán này ta làm như sau (các bạn có thể tự mình kiểm tra tính đúng đắn của cách làm này):

Sắp xếp các chi tiết thuộc nhóm $\{AB\}$ theo thuật toán Johnson, cũng làm như vậy đối với các chi tiết thuộc nhóm $\{BA\}$ (nhưng chú ý là ở đây $B$ trước, $A$ sau), các chi tiết thuộc mỗi nhóm $\{A\}, \{B\}$ sắp xếp theo một thứ tự tùy ý. Khi đó trình tự tốt nhất để gia công $m$ chi tiết là như sau:

- Máy $A$ trước hết gia công các chi tiết thuộc nhóm $\{AB\}$ (theo trình tự đã sắp xếp lại), sau đó gia công các chi tiết thuộc nhóm $\{A\}$ (thứ tự tùy ý) và cuối cùng đến các chi tiết thuộc nhóm $\{BA\}$ (theo đúng trình tự đã gia công trên máy $B$).
- Máy $B$ trước hết gia công các chi tiết thuộc nhóm $\{BA\}$ (theo trình tự đã sắp xếp lại) sau đó gia công các chi tiết thuộc nhóm $\{B\}$ (thứ tự tùy ý) và cuối cùng đến các chi tiết thuộc nhóm $\{AB\}$ theo đúng trình tự đã gia công trên máy $A$.

**Ví dụ minh họa.** Giải bài toán với các số liệu cho trong bảng sau (các chi tiết $g, h, i$ làm trên máy $B$ trước, máy $A$ sau).

| Máy \ Chi tiết | $a$ | $b$ | $c$ | $d$ | $e$ | $g$ | $h$ | $i$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $A$ *(trước)* | 1 | 0 | 4 | 5 | 2 | — | — | — |
| $B$ | 0 | 2 | 1 | 4 | 3 | 3 | 5 | 1 |
| $A$ *(sau)* | — | — | — | — | — | 6 | 2 | 4 |

Trình tự tốt nhất là:
- Máy $A$: $e,\ d,\ c,\ a,\ i,\ g,\ h$.
- Máy $B$: $i,\ g,\ h,\ b,\ e,\ d,\ c$.

Thời gian hoàn thành toàn bộ công việc là $24$ (các máy không phải chờ đợi nhau).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/115/figures/fig-06-gantt.svg' | relative_url }}" alt="Biểu đồ tiến độ gia công tối ưu 8 chi tiết trên máy A và máy B trong 24 đơn vị thời gian">
  <figcaption>Biểu đồ tiến độ gia công trên máy A và máy B</figcaption>
</figure>
