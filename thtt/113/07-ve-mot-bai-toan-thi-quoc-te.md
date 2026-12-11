---
layout: thtt_article
title: "Về một bài toán thi quốc tế"
slug: "07-ve-mot-bai-toan-thi-quoc-te"
section: "Bạn đọc tìm tòi"
author: "Dương Tấn Thành (lớp 10 chuyên toán ĐHTH Hà Nội)"
issue: 113
month: "3–4"
year: 1980
magazine_pages: "16"
lang: vi
permalink: /thtt/113/07-ve-mot-bai-toan-thi-quoc-te/
---

Trong báo *Toán học và Tuổi trẻ* số 5 năm 1979 có đăng lời giải bài toán số 2 của kỳ thi vô địch toán quốc tế lần thứ 21. Trong phần chứng minh «tất cả $5$ cạnh của một đáy lăng trụ phải được tô bằng cùng một màu», tác giả đã phân biệt hai trường hợp. Theo tôi, để lời giải gọn hơn một chút thì không cần phân hai trường hợp như vậy, chỉ cần chú ý là đỉnh $A_2$ có ít nhất ba cạnh xiên cùng màu thì thế nào cũng có hai trong ba cạnh đó nối với hai đỉnh kề nhau của đáy $B$. Từ đó suy luận tiếp dẫn đến điều vô lý. Tôi xin thể hiện ý đó trong việc chứng minh bài toán tổng quát.

### Bài toán tổng quát

*Cho lăng trụ $n$-giác có hai đáy $A_1 A_2 \dots A_n$, $B_1 B_2 \dots B_n$. Người ta tô màu các cạnh đáy và tất cả các đoạn $A_i B_j$ ($i, j = 1, 2, \dots, n$) bằng hai màu xanh, đỏ sao cho trong các tam giác có các cạnh được tô màu không có tam giác nào mà cả ba cạnh được tô cùng một màu. Chứng minh rằng nếu $n$ lẻ thì cả $2n$ cạnh đáy phải được tô bằng cùng một màu. Với $n$ chẵn thì không nhất thiết phải như vậy.*

### Chứng minh bài toán tổng quát

**1. Với $n = 2k$.** Có thể chỉ ra cách tô màu mà $2n$ cạnh đáy không cùng một màu: Tô màu xanh các đoạn $A_{2i-1} A_{2i}$, $B_{2i-1} B_{2i}$ ($i = 1, 2, \dots, k$) và các đoạn $A_i B_j$ mà $|i - j| \;\vdots\; 2$ ($i, j = 1, 2, \dots, n$). Các đoạn còn lại tô màu đỏ.

**2. Với $n = 2k + 1$.** Một số nhận xét:

- Lấy $k + 1$ đỉnh bất kỳ của một đáy thì sẽ có hai đỉnh kề nhau.
- Nếu tô màu $2k + 1$ cạnh bằng hai màu thì có ít nhất $k + 1$ cạnh được tô cùng màu.

**a) Chứng minh các cạnh của một đáy cùng màu.**

Xét chẳng hạn đáy $A$: $A_1 A_2 \dots A_n$. Giả sử các cạnh của chúng không cùng màu thì sẽ có hai cạnh kề nhau khác màu nhau là $A_{i-1} A_i$ và $A_i A_{i+1}$ ($1 \le i \le n$, $A_{n+1} \equiv A_1$, $A_0 \equiv A_n$). Từ $A_i$ có $2k + 1$ cạnh xiên nên có $k + 1$ cạnh xiên cùng một màu $(*)$ và các cạnh xiên đó nối với $k + 1$ đỉnh của đáy $B$ sẽ nối với hai đỉnh liên tiếp $B_j$ và $B_{j+1}$ ($1 \le j \le n$, $B_{n+1} \equiv B_1$). Trong hai đỉnh $A_{i-1}$ và $A_{i+1}$ sẽ có một đỉnh mà cạnh nối với $A_i$ có khác màu $(*)$, không mất tổng quát ta giả thiết đó là $A_{i-1}$. Rõ ràng các cạnh $B_j B_{j+1}$, $B_j A_{i-1}$, $B_{j+1} A_{i-1}$ phải được tô màu khác màu $(*)$ và như vậy tam giác $B_j B_{j+1} A_{i-1}$ có ba cạnh cùng màu, mâu thuẫn!

**b) Chứng minh các cạnh của hai đáy cùng màu.**

Giả sử hai đáy có hai màu khác nhau. Từ đỉnh $A_1$ có $k + 1$ cạnh xiên cùng màu, giả sử là màu $(*)$, sẽ có hai cạnh xiên trong số đó nối với hai đỉnh liên tiếp $B_i, B_{i+1}$ ($1 \le i \le n$, $B_{n+1} \equiv B_1$). Rõ ràng $B_i B_{i+1}$ có màu khác màu $(*)$, do đó $A_1 A_2$ có màu $(*)$. Như vậy thì tam giác $A_1 A_2 B_j$ có ba cạnh cùng khác màu $(*)$ *(hoặc nếu $A_1 A_2$ cùng màu $(*)$ thì từ $A_2$ lại dẫn đến tam giác cùng màu)*, mâu thuẫn!

Như vậy ta đã giải quyết trọn vẹn bài toán tổng quát. Nếu $n = 5$ thì ta có bài toán số 2 của kỳ thi quốc tế lần thứ 21 nói trên.

Bài toán này còn có thể mở rộng và tương tự hóa. Rất mong được gặp lại các bạn trên báo *Toán học và Tuổi trẻ*.
