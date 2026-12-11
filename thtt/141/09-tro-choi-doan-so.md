---
layout: thtt_article
title: "Trò chơi đoán số"
slug: "09-tro-choi-doan-so"
section: "Giải trí toán học"
author: "Nguyễn Xuân Huy"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "15"
lang: vi
permalink: /thtt/141/09-tro-choi-doan-so/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/photos/giai-tri-toan-hoc.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Giải trí toán học">
</figure>

Trò chơi này có nhiều tên gọi khác nhau như *cắm nấm*, *sáu màu* hoặc *khéo nghĩ*. Chúng ta hãy đặt tên cho nó là **trò chơi đoán số** và quy định luật chơi như sau: Người đố nghĩ một số có bốn chữ số, mỗi chữ số có thể nhận giá trị từ $1$ đến $6$ ($6$ màu). Bạn được phép đoán số đó trong vòng sáu bước. Ở mỗi bước, bạn đưa ra một số bốn chữ số để thăm dò. Người đố sẽ báo cho bạn biết kết quả thăm dò của bạn. Nếu bạn đoán đúng giá trị của một chữ số nào đó nhưng sai vị trí thì sẽ được báo một dấu trừ $(-)$; nếu bạn đoán đúng một chữ số cả về giá trị và vị trí thì được báo một dấu cộng $(+)$.

*Thí dụ:* Người đố nghĩ số $5\ 2\ 3\ 6$ (và che nó đi). Bạn đoán là $3\ 5\ 5\ 6$ thì người đố sẽ báo: $1+,\ 2-$ ($1$ chữ số đúng hoàn toàn là $6$; $2$ chữ số đúng giá trị là $3$ và $5$).

Trò chơi này đòi hỏi sự suy luận chặt chẽ, có thể nói mỗi lần chơi là một lần rèn luyện tư duy, lập luận có lý. Một người đố có thể chơi với nhiều người đoán cùng một lúc (từng người đoán độc lập với nhau).

Chúng ta hãy xét một ví dụ: Sau $4$ bước thăm dò, người đoán thu được kết quả như sau (xem Bảng 1).

Đến đây chúng ta có thể đoán được số đã nghĩ bằng lập luận như sau (chúng ta sẽ gọi một chữ số đúng hoàn toàn là *chữ số chắc đúng*, và gọi chữ số là *đúng* nếu như nó đúng về giá trị hoặc đúng hoàn toàn):

**Bảng 1**

| Bước | Số thăm dò | Kết quả |
| :---: | :---: | :---: |
| 1 | `1 2 3 4` | $1-$ |
| 2 | `5 6 1 6` | $2+,\ 1-$ |
| 3 | `5 6 4 3` | $1+,\ 2-$ |
| 4 | `5 4 6 3` | $3+$ |

Theo bước 3 và bước 4 ta thấy việc đổi chỗ giữa $4$ và $6$ đã làm tăng thêm hai dấu $+$; vậy các chữ số $4, 6$ ở bước 4 là hai chữ số chắc đúng. Kết quả ở bước 4 là $3+$ cho ta thấy trong hai chữ số $5$ và $3$ phải có một chữ số sai và một chữ số chắc đúng. Vì $4$ là chữ số đúng nên theo kết quả ở bước 1 ($1-$ cho số $1, 2, 3, 4$) ta thấy $1, 2, 3$ là các chữ số sai. Vậy $5$ là chắc đúng. Khi đó theo bước 4 số đã nghĩ phải có dạng $5\ 4\ 6\ ?$. Theo kết quả ở bước 2 ($2+,\ 1-$) số thăm dò $5\ 6\ 1\ 6$ có $3$ chữ số đúng. Nhưng $1$ là sai nên $5, 6, 6$ phải là những chữ số đúng. Vậy số đã nghĩ là $5\ 4\ 6\ 6$.

Trước khi thử chơi, xin mời các bạn phân tích thí dụ sau (Bảng 2):

**Bảng 2**

| Bước | Số thăm dò | Kết quả |
| :---: | :---: | :---: |
| 1 | `1 1 1 1` | $2+$ |
| 2 | `1 1 2 2` | $1+,\ 1-$ |
| 3 | `1 3 1 3` | $3-$ |
| 4 | `4 1 3 1` | $2+,\ 1-$ |
| 5 | `5 1 3 1` | $2+,\ 1-$ |
