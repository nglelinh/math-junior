---
layout: thtt_article
title: "Phương pháp đơn giản giải bài toán Quân mã đi tuần"
slug: "11-phuong-phap-don-gian-giai-bai-toan-quan-ma-di-tuan"
section: "Toán học và Đời sống"
author: "Hoàng Quý và Hoàng Chúng (TP Hồ Chí Minh)"
issue: 286
month: "04"
year: 2001
magazine_pages: "22–23, Bìa 3"
pages: "22–23, Bìa 3"
lang: vi
permalink: /thtt/286/11-phuong-phap-don-gian-giai-bai-toan-quan-ma-di-tuan/
---

Trong bàn cờ vua ($8 \times 8$ ô), quân mã có thể di chuyển từ $a$ đến ô $b$ khi và chỉ khi $a$ và $b$ là hai ô thuộc một hình chữ nhật $2 \times 3$ ô hoặc $3 \times 2$ ô và $a, b$ ở hai góc đối diện của hình chữ nhật ấy.

Từ giữa thế kỉ XVIII, có một trò chơi hóc búa gọi là *Quân mã đi tuần (Knight's Tour Puzzle)*, với nội dung như sau:

*Tìm đường đi của quân mã qua tất cả các ô của bàn cờ vua, mỗi ô chỉ một lần.*

Nếu quân mã trở về ô xuất phát thì đó là một *đường đi tuần khép kín*; nếu không thì đó là *đường đi tuần mở*.

Câu đố là một bài toán không dễ. Một lời giải đầu tiên (một đường đi tuần khép kín) được nhà toán học Thụy Sĩ Euler (1707–1783) tìm ra năm 1759, và nhà toán học Pháp Vandermonde (1735–1796) tìm ra năm 1771 (độc lập với Euler). Đến nay, bằng cách mò mẫm, người ta đã tìm ra nhiều lời giải khác; Hình 1 cho thấy một lời giải.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-20-quan-ma-hinh1.svg' | relative_url }}" alt="Hình 1 — Một đường đi tuần khép kín của quân mã trên bàn cờ vua 8×8">
  <figcaption>Hình 1 — Một lời giải đường đi tuần khép kín trên bàn cờ $8 \times 8$</figcaption>
</figure>

Bài toán *Quân mã đi tuần* trên một bàn cờ $n \times n$ ô ($n \ge 3$), là một bài toán quen thuộc với nhiều bạn khi học về tin học; đó là một ví dụ hay để hiểu về *thuật toán đệ quy có lần ngược (quay lui)*, dựa trên phương pháp thử – sai.

*Warnsdorff* đã nghĩ ra một phương pháp khá độc đáo giúp tìm một đường đi tuần mở của quân mã: *Xuất phát từ một ô bất kì, luôn di chuyển đến ô dính với số lượng ít nhất những ô chưa được dùng đến (hai ô dính nhau là hai ô có chung một đỉnh).* Bạn đọc có thể thử áp dụng phương pháp Warnsdorff và sẽ thấy rằng phương pháp này hạn chế được việc mò mẫm, nhưng không phải bao giờ cũng giúp tìm được dễ dàng một lời giải.

Các tác giả của bài báo này đã *tìm ra một số phương pháp khá đơn giản, giúp tìm ra dễ dàng và nhanh chóng nhiều đường đi tuần khép kín của quân mã trong bàn cờ vua. Sau đây là một trong các phương pháp đó.*

Trước hết, *ta tạm coi* bàn cờ vua là một *hình vuông $7 \times 7$ ô*, với vị trí và cách di chuyển của quân mã như trong *bàn cờ tướng*, nghĩa là quân mã (cũng như các quân khác) luôn đứng ở *đỉnh* các ô vuông và bước đi của quân mã là một đường chéo của hình chữ nhật $1 \times 2$ ô hoặc $2 \times 1$ ô (ta gọi các đường chéo đó là một *cạnh* thuộc đường đi của quân mã). Hai đỉnh là *kề nhau* nếu đó là các đầu mút của một cạnh nào đó.

Trên bàn cờ như thế một đường đi của một quân cờ có ít nhất một cạnh và không qua đỉnh nào lần thứ hai gọi là một *lộ trình*, viết tắt là (LT), nếu đi từ $a$ đến $b$ ta kí hiệu là $\text{LT}(a - b)$. Một lộ trình có hai đầu mút trùng nhau gọi là một lộ trình khép kín hay một *chu trình* (CT). Một lộ trình qua tất cả các đỉnh của một bàn cờ gọi là một *lộ trình Hamilton* (LTH). Một chu trình qua tất cả các đỉnh của bàn cờ (một lộ trình khép kín Hamilton) gọi là một *chu trình Hamilton* (CTH). Như vậy, bài toán quân mã đi tuần có thể phát biểu như sau:

*Tìm một lộ trình khép kín Hamilton (hay một chu trình Hamilton) của quân mã trên bàn cờ.*

## Phép cắt nối $\delta$ và thuật toán tìm chu trình Hamilton

Một phương pháp giải bài toán là sử dụng *phép cắt nối $\delta$* và các *chu trình biên* sau đây:

- Nếu $\text{CT}(\alpha)$ có hai đầu mút $a$ và $b$ của một cạnh lần lượt kề với hai đỉnh $c, d$ không thuộc $(\alpha)$ (Hình 2), thì bằng cách lập $\text{LT}(a - c)$ và $\text{LT}(b - d)$ sau đó cắt $\text{LT}(a - b)$, ta được $\text{LT}(c - d)$ (Hình 3), lộ trình này có hai đầu mút là $c, d$ và qua tất cả các đỉnh của $(\alpha)$. Ta gọi đây là *phép cắt nối $\delta$ cắt $\text{CT}(\alpha)$ và nối các đỉnh $c, d$ thành $\text{LT}(c - d)$* và kí hiệu là:
  $$(c, d) \times \to (\alpha).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-21-quan-ma-hinh2-h3.svg' | relative_url }}" alt="Hình 2 và Hình 3 — Phép cắt nối delta">
  <figcaption>Hình 2 và Hình 3 — Minh họa phép cắt nối $\delta$</figcaption>
</figure>

- Tất cả $64$ đỉnh (vị trí của quân mã) trên bàn cờ nằm trên $8$ dòng và $8$ cột. Các hình vuông có ít nhất một cạnh thuộc cạnh hình vuông bàn cờ lập thành *miền biên* của bàn cờ. Một cạnh $a - b$ được gọi là *cạnh biên* của bàn cờ nếu nó nằm trong miền biên. Một chu trình gồm toàn các cạnh biên được gọi là một *chu trình biên* (CT biên) của bàn cờ. Hình vuông $3 \times 3$ ô, đồng tâm với hình vuông bàn cờ, gọi là *miền lõi* của bàn cờ.

Có thể tìm một CTH trên bàn cờ theo *thuật toán* sau đây:

1. Vạch tất cả các cạnh biên của bàn cờ, được $4$ CT biên, đánh số $(1), (2), (3), (4)$ các CT biên này (Hình 5).
2. Vạch $4$ lộ trình qua tất cả đỉnh của miền lõi $\text{LT}(5 - 5^*)$, $\text{LT}(6 - 6^*)$, $\text{LT}(7 - 7^*)$, $\text{LT}(8 - 8^*)$ như trên Hình 5 (hoặc cách khác như Hình 4).
3. Thực hiện bốn phép cắt nối $\delta$ như sau:
   $$(7, 8) \times \to (1), \quad (8^*, 5^*) \times \to (2), \quad (6^*, 7^*) \times \to (3), \quad (5, 6) \times \to (4).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-22-quan-ma-hinh4.svg' | relative_url }}" alt="Hình 4 — Bốn lộ trình trên miền lõi 3×3">
  <figcaption>Hình 4 — Một cách khác vạch 4 lộ trình trên miền lõi</figcaption>
</figure>

Hình 6 cho thấy một cách thực hiện bước 3 của thuật toán. Dễ chứng minh rằng việc thực hiện thuật toán cho chu trình Hamilton của quân mã trên bàn cờ.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/286/figures/fig-23-quan-ma-hinh5-h6.svg' | relative_url }}" alt="Hình 5 và Hình 6 — Bốn chu trình biên và kết quả ghép thành chu trình Hamilton">
  <figcaption>Hình 5 (4 chu trình biên + 4 lộ trình lõi) và Hình 6 (sau phép cắt nối $\delta$)</figcaption>
</figure>

Chú ý rằng thuật toán trên đây cho ta *không chỉ một mà nhiều lời giải của bài toán*. Chẳng hạn có các cách khác thực hiện phép cắt nối $\delta$ ở bước 3: ba cách thực hiện $(5, 6) \times \to (4)$ và ba cách thực hiện $(6^*, 7^*) \times \to (3)$. Mặt khác, ở bước 2, có thể vạch trên miền lõi bốn lộ trình khác (như Hình 4 chẳng hạn), và từ đó có phép cắt nối khác dẫn đến một thuật toán khác để tìm những CTH khác trong bàn cờ.

Còn có những phương pháp khác tìm ra những CTH khác của quân mã trên bàn cờ, và có thể chứng minh rằng từ một CTH đã biết, có thể suy ra hàng nghìn CTH khác nhau. Bạn đọc muốn tìm hiểu thêm về vấn đề này, xin đọc cuốn sách của chúng tôi: *Những kết quả mới giải bài toán quân mã đi tuần*, NXB Đại học Quốc gia TP. Hồ Chí Minh, 2000.
