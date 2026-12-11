---
layout: thtt_article
title: "Tính các số hạng số liệt Fibônacci bằng máy tính bỏ túi"
slug: "10-tinh-cac-so-hang-so-liet-fibonacci-bang-may-tinh-bo-tui"
section: "Tin học"
author: "Nguyễn Dũng"
issue: 192
month: "6"
year: 1993
magazine_pages: "15"
lang: vi
permalink: /thtt/192/10-tinh-cac-so-hang-so-liet-fibonacci-bang-may-tinh-bo-tui/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/192/photos/tin-hoc.webp' | relative_url }}" alt="Tiêu mục Tin học">
</figure>

Số liệt Fibônacci là số liệt vô hạn $u_1, u_2, u_3, \dots$ với $u_1 = u_2 = 1$ và $u_n = u_{n-1} + u_{n-2}$ khi $n \ge 3$.

Ta hãy tính $10$ số hạng đầu tiên của số liệt:
$$1 \quad 1 \quad 2 \quad 3 \quad 5 \quad 8 \quad 13 \quad 21 \quad 34 \quad 55$$

Sau đây là chương trình để tính lần lượt các số hạng:

| Bước | Phím bấm |
|---|---|
| Dòng 1 | `1` |
| Dòng 2 | `M+` |
| Dòng 3 | `+` `MRC` `M-` |
| Dòng 4 | `-` `MRC` `M+` |
| Tiếp theo | *Lặp lại hai dòng cuối* |

Mỗi dòng của chương trình cho một số hạng. Hai dòng cuối mỗi lần lặp lại cho thêm hai số hạng.

**Giải thích chương trình.** Hai dòng đầu cho hai số hạng đầu của số liệt. Bấm xong, trong bộ nhớ có $u_1$ và trên khung số có $u_2$.

Dòng 3 cộng khung số với bộ nhớ. Khi bấm `M-` ta có $u_3$ trên khung số, đồng thời có $-u_3 + u_1 = -u_2$ trong bộ nhớ.

Dòng 4 lấy khung số ($u_3$) trừ bộ nhớ ($-u_2$) và cho $u_3 + u_2 = u_4$ trên khung số đồng thời có $u_4 - u_2 = u_3$ trong bộ nhớ. Mỗi lần bấm `M+` hoặc `M-` ta có một số hạng mới, đồng thời nhớ số hạng trước.

**Chú thích.** Nếu không muốn bắt đầu từ đầu, thí dụ muốn bắt đầu từ $u_9 = 34$ và $u_{10} = 55$, ta chỉ cần thay hai dòng đầu của chương trình bằng một dòng: `34` `M+` `55`.

Số Fibônacci lớn nhất mà máy tính bỏ túi thô sơ $8$ chữ số có thể cho, với chương trình trên, là:
$$u_{39} = 63\,245\,986.$$
