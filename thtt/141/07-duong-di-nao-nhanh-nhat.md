---
layout: thtt_article
title: "Đường đi nào nhanh nhất"
slug: "07-duong-di-nao-nhanh-nhat"
section: "Toán học và đời sống"
author: "Trần Vũ Thiệu"
issue: 141
month: "1–2"
year: 1985
magazine_pages: "12–13"
lang: vi
permalink: /thtt/141/07-duong-di-nao-nhanh-nhat/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/photos/toan-hoc-va-doi-song.webp' | relative_url }}" alt="Minh họa tiêu đề chuyên mục Toán học và đời sống">
</figure>

Trong đời sống hàng ngày, khi cần đi từ một địa điểm này tới một địa điểm khác ta thường phải suy nghĩ, tính toán để tìm ra một đường đi nhanh nhất. Trong thực tế có rất nhiều vấn đề mà khi giải quyết chúng cũng dẫn đến việc tìm một đường đi như thế. Chẳng hạn khi cần vận chuyển nhanh chóng một thứ hàng nào đó (hoa quả, rau tươi, thịt cá...) từ nơi sản xuất đến nơi tiêu thụ hay khi cần tiếp tế gấp lương thực, vũ khí, đạn dược... từ hậu phương ra tiền tuyến. Trong những tình huống tương tự, vấn đề được đặt ra như sau: Cho trước một mạng lưới đường giao thông, trên mỗi đoạn có ghi rõ thời gian cần thiết để đi trên đoạn đường đó (xem hình vẽ: thời gian đi từ $A$ tới $B$ tốn $6$ giờ, từ $A$ tới $C$ tốn $5$ giờ, v.v...).

Điểm $A$ (gọi là *nguồn*) và điểm $Z$ (gọi là *đích*). Hãy tìm một đường đi nhanh nhất từ nguồn $A$ tới đích $Z$?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/141/figures/fig-09-mang-luoi-duong-di.svg' | relative_url }}" alt="Mạng lưới giao thông tìm đường đi nhanh nhất từ nguồn A đến đích Z">
  <figcaption>Mạng lưới giao thông từ nguồn $A$ đến đích $Z$ với thời gian (giờ) ghi trên mỗi đoạn đường</figcaption>
</figure>

Với mạng lưới đường đơn giản thì vấn đề này không có gì khó, chỉ việc tìm ra tất cả các đường đi có thể có từ $A$ đến $Z$, rồi so sánh thời gian đi trên các đường ấy với nhau là có ngay đường đi nhanh nhất. Nhưng với những mạng lưới đường phức tạp thì cách đó không còn thiết thực nữa, vì nó mất rất nhiều thời gian và không tránh khỏi nhầm lẫn, sai sót.

Phương pháp sau đây sẽ giúp giải quyết vấn đề đó một cách khá đơn giản và có thể áp dụng cho cả những mạng lưới có hàng nghìn đường đi khác nhau mà vẫn cho kết quả khá nhanh chóng. Phương pháp này có tên gọi là phương pháp *«gán nhãn»*. Ý của phương pháp như sau: ta hãy gọi các ngã ba, ngã tư, v.v... là những *«nút»* (ví dụ nút $C$, nút $E$,... trong hình vẽ) và lần lượt gán cho mỗi nút một số gọi là *«nhãn»* như sau: ta cho nhãn của $A$ bằng $0$; sau đó trong số các đoạn đường đi từ $A$ ta chọn đoạn có thời gian nhỏ nhất (ở đây là $AC = 5$), rồi gán nhãn cho nút $C$ bằng nhãn của $A$ cộng với thời gian nhỏ nhất này: $0 + 5 = 5$. Tiếp đó trong số các đoạn đường nối một nút đã có nhãn ($A$ hoặc $C$) với một nút chưa được gán nhãn ta lại chọn đoạn sao cho thời gian của nó cộng với nhãn của nút đã được gán nhãn là nhỏ nhất, đó là đoạn $CB = CD = 4$, và gán nhãn cho nút $B$ và $D$ bằng nhãn của nút $C$ cộng với thời gian của đoạn tương ứng: $5 + 4 = 9$, v.v... Ta cứ tiếp tục làm như vậy cho đến khi đích $Z$ được gán nhãn. Nhãn của đích $Z$ chính là thời gian của đường đi nhanh nhất từ $A$ tới $Z$. Nói chung, nhãn của một nút (đã được gán nhãn) là thời gian của đường đi nhanh nhất từ $A$ tới nút đó. Để dễ xây dựng đường đi cần tìm, mỗi lần gán nhãn cho một nút ta cần ghi lại nút kia của đoạn đường mà ta đã dùng để gán nhãn cho nút đó. Chẳng hạn, ứng với nút $C$ là $A$, ứng với nút $B$ hoặc $D$ là $C$, v.v... Nhờ cách ghi này, đi ngược từ $Z$ ta sẽ tìm ra đường đi trở về $A$ và đó là đường đi nhanh nhất cần tìm.

Quá trình tìm đường đi nhanh nhất từ $A$ đến $Z$ trong mạng vẽ ở trên được tóm tắt như sau:

| Bước | Nút được gán nhãn | Nhãn của nút | Nút đã dùng để gán nhãn |
| :---: | :---: | :---: | :---: |
| 1 | $A$ | $0$ | |
| 2 | $C$ | $0 + 5 = 5$ | $A$ |
| 3 | $B$ | $5 + 4 = 9$ | $C$ |
| | $D$ | $5 + 4 = 9$ | $C$ |
| 4 | $E$ | $9 + 4 = 13$ | $D$ |
| 5 | $G$ | $9 + 6 = 15$ | $D$ |
| | $H$ | $13 + 6 = 19$ | $E$ |
| 6 | $Z$ | $15 + 3 = 18$ | $G$ |

Dựa vào bảng trên ta biết được thời gian của đường đi ngắn nhất từ nguồn $A$ tới đích $Z$ bằng $18$ (giờ) và đường đi cần tìm qua các nút $Z, G, D, C, A$ hay theo chiều thuận:

$$A \to C \to D \to G \to Z.$$

Dùng phương pháp tương tự có thể giải quyết vấn đề tìm đường đi dài nhất nối hai nút cho trước trên một mạng lưới đường đã biết. Vấn đề này thường gặp khi cần tính toán thời hạn hoàn thành các dự án theo *«phương pháp sơ đồ mạng»*.

Có những vấn đề tưởng như rất xa lạ đối với vấn đề đã nêu ở trên, nhưng cũng có thể giải quyết bằng cùng một phương pháp để tìm đường đi nhanh nhất. Chẳng hạn, cần phải truyền tin tức qua một mạng lưới thông tin liên lạc gồm nhiều khâu, ở mỗi khâu đều có một phần nguy cơ tin tức bị lộ và nguy cơ đó ở mỗi khâu có thể khác nhau. Cho nên tùy theo cách chọn đường truyền tin mà tin tức được bảo đảm an toàn nhiều hay ít. Làm sao chọn được đường truyền tin an toàn nhất (tin tức được truyền đến nơi đến chốn và ít có nguy cơ bị lộ nhất)?
