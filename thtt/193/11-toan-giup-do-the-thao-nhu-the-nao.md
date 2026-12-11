---
layout: thtt_article
title: "Toán giúp đỡ thể thao như thế nào?"
slug: "11-toan-giup-do-the-thao-nhu-the-nao"
section: "Toán học và đời sống"
author: "Đặng Hùng Thắng"
issue: 193
month: "7"
year: 1993
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/193/11-toan-giup-do-the-thao-nhu-the-nao/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Biểu trưng chuyên mục Toán học và đời sống">
</figure>

Trong một giải vô địch bóng đá quốc gia có $n$ đội tham gia. Các đội thi đấu theo thể thức vòng tròn, mỗi đội đấu một trận với tất cả các đội còn lại. Mỗi ngày, mỗi đội chỉ được phép đá nhiều nhất là một trận.

Số trận đấu của giải sẽ là $\dfrac{n(n - 1)}{2}$. Mỗi ngày tổ chức được tối đa $[n/2]$ trận. Để giải kết thúc nhanh gọn, Ban tổ chức muốn lập một lịch thi đấu trong đó mỗi ngày có $[n/2]$ trận. Giải sẽ kéo dài $n$ ngày với $n$ lẻ và $n - 1$ ngày nếu $n$ chẵn. Đó là thời biểu ngắn nhất có thể.

Làm thế nào để lập một lịch như vậy một cách nhanh chóng và khoa học? Làm thế nào để đưa ra một quy trình chung để có thể áp dụng được cho mọi mùa thi đấu bóng đá? Ở đây thể thao đã phải kêu gọi sự giúp đỡ của toán học.

Ta hãy cố định một số $i$ ($i = 1, 2, \dots, n$). Với mỗi số nguyên $a$ ($a = 1, 2, \dots, n$) có tồn tại duy nhất số nguyên $b \in \{1, 2, \dots, n\}$ sao cho $a + b \equiv i \pmod{n}$ (cụ thể $b = i - a$ nếu $a < i$ và $b = n + i - a$ nếu $a \ge i$).

Ta gọi $b$ là số *$i$-liên hợp* của $a \pmod{n}$. Hiển nhiên nếu $b$ là $i$-liên hợp của $a \pmod{n}$ thì $a$ cũng là $i$-liên hợp của $b \pmod{n}$. Nếu số $i$-liên hợp của $a$ bằng $a$ ta nói $a$ là *$i$-tự liên hợp* $\pmod{n}$. Dễ thấy rằng nếu $n$ lẻ thì với mỗi $i$, có duy nhất một số $i$-tự liên hợp $\pmod{n}$. Đó là số $i/2$ nếu $i$ chẵn và là số $(n + i)/2$ nếu $i$ lẻ. Nếu $n$ chẵn thì sẽ không có số $i$-tự liên hợp $\pmod{n}$ với $i$ lẻ, nhưng với $i$ chẵn có hai số $i$-tự liên hợp $\pmod{n}$. Đó là các số $i/2$ và $(n + i)/2$.

Ta hãy đánh số các đội tham dự từ $1$ đến $n$. Trong trường hợp $n$ lẻ quy trình lập lịch là như sau:

Trong ngày thi đấu thứ $i$ ($i = 1, 2, \dots, n$) đội mang số $a$ sẽ gặp đội mang số $i$-liên hợp với $a \pmod{n}$ còn đội mang số $i$-tự liên hợp $\pmod{n}$ sẽ nghỉ. Như vậy nếu $n = 2k + 1$ thì mỗi ngày sẽ có $k$ trận đấu với $2k$ đội tham dự và một đội nghỉ.

Chẳng hạn với $n = 7$ dùng quy tắc trên ta nhanh chóng lập được lịch sau:

| Ngày 1 | Ngày 2 | Ngày 3 | Ngày 4 | Ngày 5 | Ngày 6 | Ngày 7 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 – 7 | 2 – 7 | 1 – 2 | 1 – 3 | 1 – 4 | 1 – 5 | 1 – 6 |
| 2 – 6 | 3 – 6 | 4 – 6 | 5 – 6 | 2 – 3 | 2 – 4 | 2 – 5 |
| 3 – 5 | 4 – 5 | 3 – 7 | 4 – 7 | 5 – 7 | 6 – 7 | 3 – 4 |
| 4 nghỉ | 1 nghỉ | 5 nghỉ | 2 nghỉ | 6 nghỉ | 3 nghỉ | 7 nghỉ |

*(Lịch thi đấu bóng đá của 7 đội mang mã số $1, 2, 3, 4, 5, 6, 7$.)*

Trong trường hợp $n$ chẵn, $n = 2k$ hơi có một chút rắc rối. Nếu ta làm như ở trường hợp $n$ lẻ thì ở ngày thứ $i$ (với $i$ chẵn) sẽ có hai đội mang số $i/2$ và $(n + i)/2$ nghỉ thi đấu do đó chỉ có $k - 1$ trận. Nếu ta cho hai đội này gặp nhau thì ở ngày $i + k$ (nếu $i \le k$) hoặc ngày $i - k$ (nếu $i > k$) hai đội này lại gặp nhau nữa vì $i/2 + (n + i)/2 = i + k$. Vì thế ta phải cải biên như sau:

Tách một đội ra chẳng hạn đội $n$. Trong ngày thi đấu thứ $i$ ($i = 1, 2, \dots, n - 1$) đội mang số $a \in \{1, 2, \dots, n - 1\}$ sẽ gặp đội mang số $i$-liên hợp với $a \pmod{n - 1}$. Đội mang số $i$-tự liên hợp $\pmod{n - 1}$ sẽ gặp đội $n$. Như vậy mỗi ngày có $k$ trận và giải kéo dài trong $2k - 1 = n - 1$ ngày.

Chẳng hạn với $n = 8$ dùng quy tắc trên ta có ngay lịch sau:

| Ngày 1 | Ngày 2 | Ngày 3 | Ngày 4 | Ngày 5 | Ngày 6 | Ngày 7 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 – 7 | 2 – 7 | 1 – 2 | 1 – 3 | 1 – 4 | 1 – 5 | 1 – 6 |
| 2 – 6 | 3 – 6 | 4 – 6 | 5 – 6 | 2 – 3 | 2 – 4 | 2 – 5 |
| 3 – 5 | 4 – 5 | 3 – 7 | 4 – 7 | 5 – 7 | 6 – 7 | 3 – 4 |
| 4 – 8 | 1 – 8 | 5 – 8 | 2 – 8 | 6 – 8 | 3 – 8 | 7 – 8 |

*(Lịch thi đấu cho 8 đội bóng mang mã số $1, 2, \dots, 8$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/193/photos/bong-da.webp' | relative_url }}" alt="Minh họa thi đấu bóng đá">
</figure>

**Bài tập:**

1. Các bạn ở các lớp chuyên tin học hãy lập chương trình cho máy tính thực hiện thuật toán lập lịch trên.
2. Dĩ nhiên đây không phải là cách lập lịch duy nhất. Các bạn hãy nghĩ ra thêm các cách khác, xem có cách nào tốt hơn cách lập trên hay không?
