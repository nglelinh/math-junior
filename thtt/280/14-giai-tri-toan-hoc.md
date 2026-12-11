---
layout: thtt_article
title: "Giải trí toán học: Giải đáp «Cộng xoay» — Niêu cơm Thạch Sanh"
slug: "14-giai-tri-toan-hoc"
section: "Giải trí toán học"
author: "Bính Nam Hà, Xuân Trung"
issue: 280
month: "10"
year: 2000
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/280/14-giai-tri-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/280/photos/banner-giai-tri.webp' | relative_url }}" alt="Giải trí toán học">
</figure>

## Giải đáp: Cộng xoay

Giả sử bảng trong hình 1 (khi chưa xoay) gồm $3$ hàng $(a_1, a_2, a_3)$, $(a_4, a_5, a_6)$, $(a_7, a_8, a_9)$ thỏa mãn bài toán. Ta có:
$$\overline{a_1a_2a_3} + \overline{a_4a_5a_6} + \overline{a_7a_8a_9} = 2000.$$
Suy ra:
$$100(a_1 + a_4 + a_7) + 10(a_2 + a_5 + a_8) + (a_3 + a_6 + a_9) = 2000$$
nên $(a_3 + a_6 + a_9) \mathbin{\vdots} 10$.

Nếu $a_3 + a_6 + a_9 = 20$ thì $(a_2 + a_5 + a_8 + 2) \mathbin{\vdots} 10$, do đó $a_2 + a_5 + a_8$ bằng $8$ hoặc $18$. Suy ra $a_1 + a_4 + a_7$ bằng $19$ hoặc $18$. Từ đó $a_1 + a_2 + \dots + a_9 > 45$, vô lí. Nên:
$$a_3 + a_6 + a_9 = 10. \qquad (1)$$
Từ đó $a_2 + a_5 + a_8$ bằng $9$ hoặc $19$. Lập luận như trên chỉ có:
$$a_2 + a_5 + a_8 = 9. \qquad (2)$$
Khi đó $a_1 + a_4 + a_7 = 19$ $(3)$ nên $a_1 + a_2 + \dots + a_9 = 19 + 9 + 10 = 38$. Vì $45 - 38 = 7$ nên chữ số bị loại là $7$.

Khi xoay bảng ta có $\overline{a_7a_4a_1} + \overline{a_8a_5a_2} + \overline{a_9a_6a_3} = 2000$. Lập luận tương tự trên có:
$$a_1 + a_2 + a_3 = 10 \quad (4), \qquad a_4 + a_5 + a_6 = 9 \quad (5), \qquad a_7 + a_8 + a_9 = 19 \quad (6).$$
Từ $(1), (2), (6)$ suy ra $a_7 + a_8 + a_9 = a_2 + a_5 + a_8 + a_3 + a_6 + a_9$ hay $a_7 = a_2 + a_5 + a_3 + a_6$, từ đó $a_7 \ge 0 + 1 + 2 + 3 = 6$. Vậy $a_7$ chỉ có thể là $6, 8$ hoặc $9$.

Từ $(1), (2), (3), (4), (5), (6)$ có:
$$a_1 + a_4 = a_8 + a_9 = 19 - a_7 \quad (7), \qquad a_1 + a_2 = a_6 + a_9 = 10 - a_3 \quad (8), \qquad a_8 + a_2 = a_6 + a_4 = 9 - a_5 \quad (9).$$
Từ $(7), (8), (9)$ lần lượt thay $a_7 = 6, 8, 9$ ta tìm được $6$ bảng ứng với hình 1 (và đối xứng qua đường chéo phụ được thêm $6$ bảng ứng với hình 2):

| Bảng 1 | Bảng 2 | Bảng 3 | Bảng 4 | Bảng 5 | Bảng 6 |
|---|---|---|---|---|---|
| `9 1 0` | `5 4 1` | `6 4 0` | `6 3 1` | `6 1 3` | `4 1 5` |
| `4 3 2` | `6 3 0` | `5 3 1` | `5 4 0` | `4 0 5` | `6 0 3` |
| `6 5 8` | `8 2 9` | `8 2 9` | `8 2 9` | `9 8 2` | `9 8 2` |

*Nhận xét.* Rất nhiều bạn đọc giải tốt bài này; đáng khen em Nghiêm Thái Dương lớp 3A1, tiểu học Lý Tự Trọng, Thái Bình là bạn đọc nhỏ tuổi nhất cũng tìm được $1$ đáp án. *(BÍNH NAM HÀ)*

## Niêu cơm Thạch Sanh

Thạch Sanh có niêu cơm đựng nhiều hơn $2$ bát cơm và đem chia cơm cho binh sĩ theo cách sau đây. Mỗi lần lấy ra một nửa số cơm có trong niêu đem chia nhưng bớt vào niêu $1$ bát. Hỏi Thạch Sanh có thể chia cơm vô hạn lần không?

*XUÂN TRUNG*
