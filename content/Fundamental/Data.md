---
title: 💽 Data
summary:
date: 2020-03-25 08:02:32 +0100
updated: 2026-01-02 19:16:22
tags: fundamental
---
# Data
## Database

- Data management: File - RDB - NoSQL
- ACID
- Atomicity
- Consistency
- Isolation
- Durability
- How would you find the most expensive queries
- NoSQL, for document and relational db
- NoSQL, CAP theorem
- N+1 Problem

#### 디비 설계 시 고려사항
- 데이터 양
- 인덱스


#### 대용량 작업
- 람다에서 한번에 많은 요청을 비동기로 하게 될 때 최대요청량을 제한 (p-limit)
- 대용량의 검색이 필요할 때 무조건 paging 또는 iterator 또는 stream을 써야 메모리 문제가 발생하지 않는다는 것
- select 시 10만 건 이상이 조회되는 경우 피하기 위해 stream 이나 paging 필요함
	- paging도 10만건 넘는 대용량에서는 성능이 딸려서 기간 제한을 두거나 카운트를 안하고 다음 페이지, 마지막 페이지로만 이동하게 시킴
	- 메모리가 한정적이기 때문에 select를 계속 들고 있어도 안되고 조작도 힘듬
- 스프링에서 메모리가 계속 쌓이는 원인 중 2차캐시를 사용 중이면 old 메모리를 gc가 잘 회수해가지 못한다. gc가 잘 동작하도록 유도해줘야 한다
	- 일단 2차캐시 끄니까 메모리 사용량이 줄어듬. 계속 쌓이던게 잘 안없어져서 계속 늘어남


## 람다 아키텍처

1억건의 데이터가 매일 쌓인다면 이것을 조회할 때 오래 걸린다

이를 해결하기 위해 매일 하루를 요약한 테이블을 만들면 1년의 데이터가 365줄로 요약된다
근데 실시간 데이터는 반영이 안되므로 이를 위해 실시간 데이터를 계속 업데이트 해준다

기존 테이블에 실시간 테이블이 붙는 방식

하둡이 배치처리를 하는 방식이라 빅데이터에 쓰인다

## JPA

ORM이 코드의 객체성과 DB의 관계성을 매꾸기 위해 나왔다고 한다.
그래서 DB를 item.getName() 이런 식으로 호출할 수 있게 되었다.
마이크로서비스에서 다른 서비스의 데이터를 item.getName() 처럼 가져오려고 했던게
ORM에서 이미 나온 생각이었다.

API gateway가 이를 구현해서 호출하도록 하면 모놀리스 그대로 마이크로서비스화 되지
않을까?

C#의 Linq는 SQL문처럼 작성하고 선언형으로 작성함으로서 함수형 아키텍처의 이점을
가져가려고 한다.

## Redis

- http://highscalability.com/blog/2019/9/3/top-redis-use-cases-by-core-data-structure-types.html
- Chained Linked List에는 약점이 있습니다. 한 Bucket 안에 데이터가 많아지면 결국 탐색 속도가 느려집니다. 이를 위해서 Redis는 특정 사이즈가 넘을 때 마다 Bucket을 두 배로 확장하고, Key들을 rehash하게 됩니다.
  - https://tech.kakao.com/2016/03/11/redis-scan/
- hash를 쓰면 일정 크기 이하까지는 ziplist라는 형태로 저장된다
- 메모리 사용이 많아져서 swap을 쓰게 되면 접근하는데 속도가 떨어진다
- maxmemory 확인
- keys, flushall 보다 scan 사용

#### data structure [[redis]]

- set vs hash vs strings in article
- ? which type fit for index file -- hash?
- true,false type -> bitmap 1.2M 10,000,000
	- [source](t.ly/KqGO)

#### redis hash crud

json data

- HMSET -> HSET
- HMGET
- HSCAN

## elasticsearch

- Argument
  - cluster, node, replica
  - index
  - documents with properties
- Search
  - get
  - search(match)
  - term
  - should, must, must not
- Type
  - completion
  - keyword
  - custom
  - text
  - date
- 증분 색인

#### elasticsearch

기본

- 인덱스 생성 후, 그 안에 도큐먼트를 넣는다
- Type, Id는 뭐지
  - Type은 원래 인덱스 안에서 카테고리 역할이었는데 없어질 예정이라고 한다.
  - 고정값으로 생각해도 되겠다(\_doc) 6.7 버전에서 \_doc으로 고정되었다
  - Id는 도큐먼트를 인식할 수 있는 값, db에서 primary key 같은 느낌
- 맵핑 - 데이터 형태 지정
- 쿼리를 안넣으면 전체검색이 된다는데? - ok
- 토크나이저와 아날라이저를 구분, analyzer가 tokenizer를 포함할 수 있다 +
  synonym도 포함 한다
- index 끼리 shard 할 수 있고, routing 하는 기능이 있다

정보

- tokenizer 설치 후 리스타트 해줘야 한다.
- 인덱스 수정은 힘들고, 새로 만들어서 리인덱싱 해줘야 한다.
- elasticsearch로 데이터를 관리하는 것은 우선순위 큐를 이용하는 것과 비슷한
  느낌이다. es에 넣으면 내부에서 기대하는 로직을 수행하고, 결과값을 기대했던대로
  받는다.
- 검색 기능은 Lucene이 담당하고 elasticsearch는 클러스터의 기능을 담당한다.

궁금한 것

- [x] 쿼리에 어떤 것들을 쓸 수 있는지, must, should,
- [x] 분석기 설정한 인덱스에서 검색했는데 결과가 동일함
- [x] 초기화를 elasticsearch에서 할지, api server에서 할지?? ✅ 2026-06-23
- [x] update할 때 기존에 것에 추가하는 작업이 안됨 ✅ 2026-06-23
- [x] 전체 검색이 전체를 검색 안한다. 카운트는 정상적으로 세는데 hit는 하다
      마나? default size가 10이었다.

#### synonym and user dictionary

userdict.txt 와 synonyms.txt를 준비해두고 인덱스 생성

```
> curl -X PUT "localhost:9200/analyze?pretty" -H 'Content-Type: application/json' -d'
{
  "settings": {
    "analysis": {
      "tokenizer": {
        "nori_user_dict": {
          "type": "nori_tokenizer",
          "decompound_mode": "mixed",
          "user_dictionary": "userdict.txt"
        }
      },
      "analyzer": {
        "korean_analyzer": {
          "filter": [
            "pos_filter_speech", "nori_readingform",
            "lowercase", "synonym", "remove_duplicates"
          ],
          "tokenizer": "nori_user_dict"
        }
      },
      "filter": {
        "synonym" : {
          "type" : "synonym_graph",
          "synonyms_path" : "synonyms.txt"
        },
        "pos_filter_speech": {
          "type": "nori_part_of_speech",
          "stoptags": [
            "E", "J", "SC", "SE", "SF", "SP", "SSC", "SSO", "SY", "VCN", "VCP",
            "VSV", "VX", "XPN", "XSA", "XSN", "XSV"
          ]
        }
      }
    }
  }
}'
```

#### elasticsearch

user dictionary가 수정되면 다시 읽어야 하고, 인덱스를 close, open 해야 한다
user dictionary는 인식하지 못하는 단어를 인식하게 하는 것이고

- 신조어, 고유명사의 경우에 추가
  synonyms는 인식한 단어들 중에 다른 단어도 같이 검색되게 하는 것
- 사릉해, 얼굴-와꾸 등 기존 단어가 있는데 추가 검색이 필요한 경우 추가

#### elastic search

security

- don't bind to a public ip
- proxy all client requests to elastic search
- disable dynamic scripting(pre 5.x version)

design
index management patterns

- monolith
- rolling indexes(time based events)

query
term, bool

- smallest number of terms as possible
- use filter context for static, non-full-text term queries
- scripts will show down your searches

? how to manage score? (weight)


## 클릭하우스

- 분석용 데이터를 저장하기 좋은 데이터베이스
- Postgres에서 저장한 트랜잭션 데이터를 분석을 위해 옮기는게 일반적인 사용 방법
- 그래서 CDC 도구를 이용해서 rdb에서 옮기는 것도 구성할 수 있음
- 실시간 복제 : postgres -> cdc -> kafka -> clickhouse
- 배치성 복제 : postgres -> airflow -> clickhouse
- aws athena가 이 역할을 할 수 있다고 한다. 좋은데?
	- 실시간성이면 클릭하우스가 성능면이나 비용면이나 나을 것이고
	- 배치성으로 구해도 괜찮으면 athena로도 감당 가능 할 것 같다


---

## 데이터 관리방법

과거의 기록이 필요할 때 찾아지려면?
조선시대의 기록이 책의 형식으로 남아있는데 사료를 남기는 것의 중요성이 여기서 인식이 된다
그 중 직급을 적어놓은 책이 있는데 이 책은 직급에 해당하는 사람이 바뀌게 되면 책을 다시 써야될 것 같다
아니면 특정한 직급만 모아놓은 책을 만들 수도 있을텐데 관리를 다르게 해야되고 여러번 같은 내용을 작성하게 된다
데이터를 남기는 것의 중요성은 인식되었는데 책에는 한계가 있다
블록체인과 데이터를 어떻게 이용하면 데이터를 쉽게 관리할 수 있을까

#### 회사 데이터

데이터는 계속 쌓인다
필요없는 데이터를 정리해도 데이터는 쌓인다
데이터를 가공하는 것은 나중에 하더라도 최대한 많은 정보를 모으면 추후에 도움이
될 수 있다 - 추후를 대비하는 것은 코딩을 할 때는 당장 안쓰면 앞으로도 안쓴다고 하지만
데이터는 또 다른 것일까
데이터를 어떻게 보관하고 가공하고 관리할까
현재 이용되는 데이터, 잠재적으로 필요한 데이터, 남겨진 데이터
가득 쌓여있는 데이터를 안전하게 보관해야 되서 또 사본도 저장해야 한다
백업과 압축

잘 보관하려면 여러 위치에 여러 번 저장하면 될 것 같다.
그리고 격리된 장소에.

데이터를 잘 쓴다는 것은 무엇일까
원하는 데이터를 빠르게 가져올 수 있으면 될까

하둡 등 데이터 관리 툴은 어떤 가치를 주도록 설계 되있을까

데이터를 저장하는 형식은 어떤 것이 좋을까
csv, json, 순수 텍스트
순수 텍스트를 json으로 변환해서 사용할 수 있긴 있다
json을 순수 텍스트로 가공하기는 쉽지만
순수 텍스트를 json으로 가공하려면 신경을 써야 한다

#### computer and data

- big data make compute better work
- but I want make something that without data

#### 데이터, 메모리, 기억, 히스토리

## input 소스는 계속 쌓이는데 처리도 바로 하지 못하고

처리하려고 접근을 해도 바로 처리가 안되는 것이 있다.
이 지연상태가 답답함을 만든다
처리를 하면 어떻게 처리를 해야할까
일일이 모든 글의 리뷰를 남기면 좋겠지만 쉽지 않다

## 연상력

하나의 물체를 볼 때 여러 영역의 것들을 연상하고 연결하는 능력
연상력과 기억력
관련 영역에 있는 것을 연상하는 것도 중요
관련 영역에 없는 것을 연상하는 것도 중요
타이머를 개발한다고 했을 때
시계의 기능이 어떤 것이 있는지도 연상해보고
시계바늘을 또 다른 영역과 연상해보고

## memory

노트에 모든것을 기억하려고 하면 기억하려는 능력을 발달시키지 않으려 한다
플라톤의 대화에도 이런 이야기가 있다고 한다
[[Information#About write to a paper]]

#### 하루키는 생각을 노트로 안적는다고 한다

김중혁 작가도 그렇게 한다고 본 것 같다
중요한 생각이라면 다시 생각날 것이라 생각한다고 한다
하지만 나는 모든 것을 적으려고 한다
적어서 누적된 것을 보면 잊었던 것이 떠오르니까

#### 기억 기록

기억을 단련하면 좋다
근데 잊어버린 기억이 너무 많다
공부를 해도 시간이 지나면 까먹는다
기록에 의존하지 않고 잘 이용해야 한다

#### 내가 모르는 것들, 재밌는 것들이 그곳에 무수히 있다고 생각되었고 그것들을 놓치고 싶지 않았다

지금도 마찬가지고, 분명 저곳에는 내가 원하는 것이 수없이 많이 있을 것이기 때문에 찾고 또 찾아도 채울 수 없는, 다 찾을 수 없는 것이다. 하지만 못찾은 것들이 너무 아쉽고 뒤처진다는 느낌도 든다.
새로운 정보, 좋은 정보를 얻고 싶은데 모두 가질 수는 없다. 하지만 가질 수 있을거란 미련이 계속 생긴다

#### 1에서 20까지 있을 때 7번을 보고있으면 마음이 초조해진다

나머지 것들이 뭔가 있을 것 같아서
그렇다고 7번이 마음에 들었는데 넘어가면 7번을 잊을까봐 걱정된다

#### 좋은 정보를 다 알고 싶다는 것은 욕심이다

조절해야한다

새로운 분야의 정보를 습득하는 것과
깊게 파고들 때의 공부 방식은 다른가?

가치판단이 필요한 경우?
정보 전달을 목적으로 하면 가치 판단이 없는 것이 나은 것 같다
경험 공유의 목적이라면 가치 판단이 있어도 될까

#### 웹서핑과 인박스

웹서핑을 통해 의외의 발견을 하면 기분이 좋다
하지만 인박스에 많은 것이 남아있고 웹서핑은 효율이 떨어지기 때문에 우선순위를 생각할 필요가 있다
그때그때 하고싶은게 있고
그냥 웹서핑으로 내가 뭘하고싶은지 찾고 싶을때가 있고
인박스에 넣어놓은 것을 볼 때도 있다

#### 맞춤형 서비스와 정보 공유

개인 맞춤 서비스는 감시도구가 많을 수록 잘 써질 수 밖에 없다
주의해야 한다

정보 조직
어떤것을 보여주느냐에 제작자의 판단이 안들어갈 수 없다
투명한 정보제공은 가능한가?

모든 서비스는 사람이 만들기에 만든 사람의 영향이 들어간다
블록체인도 개발자가 피할 수 없는 이득을 가지게 되어있다

#### 중첩 구조보다

같은 구조인데 연결을 확인할 수 있는 구조가 좋을 것 같다

태그도 그렇고, 그래프도 그렇다.

마이크로서비스에서 데이터 연결 시 연결용 필드만 추가해서 연결해서 호출할 수 있도록 하면 좋겠다

- 근데 RDBMS의 관계 1:N, N:M 구조를 잘 구현하려면 그냥 RDBMS를 쓰는게 낫지
  않을까

Clean Architecture에서도 나오듯이 순환 참조 구조가 되면 복잡해진다.

DAG라는 데이터 형식으로 관리하는 방식이 있다.

## Search

#### permutations

data = 서피스 프로, 서피스프로
search 서피스 프로 -> result = 2 object?
reaching in bottom line,
rendering comment object

#### 기본 기능

- 검색어에 -<키워드> +<키워드> 를 사용 가능하도록
- 유의어 검색

---

#### graphql

유저와 제품이 있으면
제품은 하나의 유저를 가지기 때문에 제품과 유저는 묶일 수 밖에 없다?
그러면 마이크로서비스에서 유저와 제품은 하나가 되어야 하나?

백엔드에서 만든 로직을 클라이언트에서 일부분만 가져다 쓰는 것이 장점인가?
백엔드에서 대충 던져줘도 클라이언트에서 조합해서 쓰는 것은 안되나?

user를 가져오고 그 user의 ID를 이용해서 comment를 가져오려고 한다.
user 안에 comment가 있는게 아니라 comment안에 user가 있어서 반대로 찾으려고
한다.

#### board 상태 수정

텍스트만 허용되던 댓글창에 이미지와 동영상을 받아들이게 하려면
1년 정도 이내의 글들에 한해 텍스트 필드를 확장시키는 작업을 하고,
댓글의 속성을 변경하면 될까

텍스트 필드를 변경하는 동안에 다른 사람이 접근하면 문제가 생기나?

## 하둡 하나로 단일 진실 원천을 만드려고 하는 것

cqrs에 하둡을 쿼리용 디비로 두고
각 서비스가 커맨드를 한다?
서비스에 캐시 - 서비스 - 디비를 둬도 될까
캐시의 위치 더 좋은데가 있을까.

이 아키텍처에서
검색 기능을 추가할 때 쿼리만 가져오면 되나?
유저들의 기록을 바탕으로 제품 추천도 해줄 수 있나?

- 어떤 데이터 영역이 문제를 일으킨게 전체에 영향을 주기 때문에 마이크로서비스가
  나왔다. 그러면 하둡은 서비스와는 별개로 백업용으로 운영되어야 하려나...

#### 단일 원천

진실의 원천
오컴의 면도날
추론의 건전성

#### 데이터 저장소는 Bigquery이고 이를 불러오는 것은 다른 툴에서 할 수 있다

툴을 다른걸 쓰더라도 데이터는 같은 것을 쓸 수 있도록 할 수 있다


# Data Structure
## How to choice Data Structure

- how to access
- memory space
- ordered
- concurrency
- duplicates
- mutable
- read, write frequency
- size
- 데이터 분포, 입출력빈도

## Base

#### search, add, remove, sort

#### Data Type

- int, char, long
- memory assign to fix size

```c
// C
int a = 1
int b = 2
// a address = 0x0000
// b address = 0x0004
```

#### Arrays

- memory address sequentially called by fixed size
- in Python, but flexible list
- add or remove element then other element need shift. it is slow.
- search O(1), add, remove O(n)
- also called by List
- von neumann used array in 1945, for merge sort

```c
// C
int a[2]
int b[2]
// a address = 0x0000
// b address = 0x0008
```

```py
# python
a = 1
b = 2
c = []
d = []
# a address = 0x000080
# b address = 0x000080 a == b
# c address = 0x000000000040
# d address = 0x0000000000c0 c size is 80
```

#### Linked lists

- So linked list is for solve this problem. -> reduce ADD, REMOVE time.
  - but linked list need time to find behavior.
  - add, remove O(1)
  - but search O(n) -> search O(n) means it is add to be O(n) as well
  - linked list is based on Trees
- list has limit extend size (delete, insert)
- benefit: insert time
- disadvantages: finding. n(th) node takes time to n[O(n)]

```py
class Node:
 def __init__(self, data):
  self.data = data
  self.next = None

class LinkedList:
 def __init__(self):
  node =
```

```go
type Node struct {
 data int
 next Node
}
```

```
a1 = new Node(5)
a1.insertAfter(10)
insertAfter(int item) {
  next = new Node(item, next)
}
//a1 => item 5, next (item 10, next)
```

#### Hash Table

- Hash by Hash function
- Collision management is key issue
- If hash function is good, then **search** speed is O(1), most quick

#### Graphs

- edge, vertex(point)

#### Binary trees

#### Maps

- why need map type?

#### Stack, Queue, Heap

[[Computer_Science#MEMORY]]
메모리에서의 용어, 자료구조에서의 용어가 각각 있다.

- 스택
- 동적
- 스택은 프로그램이 자동으로 사용하는 임시 메모리 영역
- 지역변수는 스택에 저장
- 버퍼메모리 사용시 스택은 후입선출
- 함수를 호출한 후에 원래 자리로 돌아오려면 원래 자리를 저장해 둬야 되는데 그곳이 스택
- 힙
- 정적
- 전역변수와 static 변수 등은 메모리의 데이터 영역에 저장됨
- 힙은 프로그래머가 스스로 할당한 메모리 영역
- 버퍼메모리 사용시 힙은 선입선출

자료구조에서의 스택,큐

- 스택 : 후입선출하는 구조, 깊이 우선 탐색
- 큐 : 선입 선출, 너비 우선 탐색
  - list isn't good make queue. delete need moving every node. it is slow O(n)
- 힙 : 완전 이진 트리

## Algorithm

- sort, search
- 무결성,복잡도 분석, 그래프 알고리즘, np-완비

#### DFS

#### BFS

```py
def bfs(graph, root):
    visited = set()
    queue = deque([root])
    while queue:
        child = queue.popleft()
        for neighbour in graph[child]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
```

![[image.gif]]


사전 지식이 필요
- 트리, 그래프 (링크드리스트)
- 큐

1차원 --> 2차원

어떻게 트리 구조나 그래프 구조가 들어올 문제라는 것을 알 수 있을까
- 경로탐색
- 네트워크

개발하면서 궁금했던거
- 입력값이 다 2차원 배열로 들어오나? -> 아닐수도 있음. 임의로 2차원배열의 경로형태로 만들어서 풀이를 하는 경우도 있음
- 현재위치를 어떻게 기억하지? -> 트리는 일반적으로 방향이 있음. 방향이 없다면 전방향에서 플래그값으로 확인 필요
- 이미 들렸던 곳을 어떻게 체크하지?
- 입력값이 2차원 배열이 아닐때 2차원 배열 구조로 쉽게 만드는 법
- 또는 2차원 배열로 만드는게 좋겠다는 걸 알아차릴 수 있는 방법


```js
class Queue {
  constructor() {
    this._arr = []; 
  }
  enqueue(item) {
    this._arr.push(item); 
  } 
  dequeue() { 
    return this._arr.shift(); 
  } 
} 
const queue = new Queue(); 
queue.enqueue(1);
queue.enqueue(2);
queue.enqueue(3);
queue.dequeue(); // 1
```

#### Using Hash Tables

#### Variables/Pointers manipulation

#### reverse linked list (duplicates, removing duplicates)

#### Binary search

#### sorting fundamentals

- quicksort (1959 by tony hoare)
- mergesort (1945 by von neumann)
  - 나누고 합치는 정렬
  - 가장 작게 나누고 정렬 후 한 단위씩 합치면서 재정렬한다. O(n log n)
- bubblesort
  - 맨 앞부터 인접한 두 원소 비교 후 큰 숫자를 뒤로 옮기면서 맨 뒤에 제일
    큰 숫자가 가게 된다. 맨 앞까지 전체 순회 반복.
    간단하지만 성능상 별로 좋지 않다 O(n^2)

#### Greedy algorithms

#### Recursion

#### Divide and conquer

- quick, merge sort

#### Dynamic Programming and memoization

- save previous result, O(n)
- solving to make problem to subproblem, it's like a Divide and Conquer, but
  difference is DP use result many time, but DaC use one time.
  DP for memoization, DaC for problem divide(n/2).
- DP can use in overlapping subproblem(fibonacci)
- memoization need lots of space complexiety, sliding window can make better.

#### Graph traversal

- Dijkstra algorithm : find shortest way in graph (if negative exist, can't use)
  checked-way queue, distance array, remain-way queue

다익스트라 (음수 있으면 안됨)
벨먼 포드 (음수 확인은 가능)
a\*(에이스타) - 다익스트라 개선버전

#### 순열, 조합

#### Binary

이진수 활용법

- 정해진 크기가 있는 배열의 유무 감별
  - 0010000
- 보수
- xor
- 피자 토핑처럼 특정한 요소를 선택할지에 사용

#### 쿼드 트리 뒤집기

```
# xxwww bxwxw bbbww xxxww bbbww wwbb
# w -> w
# xbwwb -> xwbbw

# 한 글자씩 계산해서 뒤집어서 더한다
func reverse(character *char) string {
  char head = *character
  ++character
  if (head == 'b' || head == 'w') {
    return head
  }

  upperLeft = reverse(character)
  upperRight = reverse(character)
  lowerLeft = reverse(character)
  lowerRight = reverse(character)

  return "x" + lowerLeft + lowerRight + upperLeft + upperRight
}

```

#### 알고리즘

수행 시간 - 입력의 크기 등이 영향을 미친다

인덱스로 로직을 처리하는 작업에서 배열의 길이가 1개인 것을 놓치면 안되겠다
끝에 있는 것도 체크를 잘 해야겠다
범위를 검사하는 것은 2가지만 체크하면 된다

a에서 b를 모두 감싸던지, a에서 b 안에 들어와 있던지

1/10 * 3 과 3/10을 비교하면 실수부분 계산이 정확하지 않아서 다르다고 나온다
10^20/x *x == 10^20을 하면 약분부터 하지 않기 때문에 계산 값이 큰 것부터 계산된다

#### 우선순위 큐

힙은 완전이진트리의 형태를 말함
힙의 구현이 우선순위 큐의 구현이 될 수 있다

우선순위 큐를 왜 쓰는지 이해가 안됐는데
우선순위가 있는 값을 삽입할 때 그 위치를 파악하려면 전체 리스트를 순회하는 것이
불합리해서
차라리 우선순위를 바로 계산하는 형태로 만들어서 삽입 시간을 빠르게 하기
위해서라고 한다

일리가 있다

근데 이게 데이터를 미리 다 받아둔 다음 한번에 정렬하는 것과 비교하면 어떤 상황에
써야할지 감이 안온다
우선순위 큐가 가장 효율적인 상황은?
애초에 우선순위 큐를 리스트로 구현가능하다
근데 삽입시간을 줄이는 목적을 위해 힙을 이용해서 우선순위 큐를 구현하는 것이
좋을 것 같다

데이터의 크기가 너무 클 경우

우선순위 큐는 사실 기본 자료구조를 이용한 집합판인 것 같다
탐색에 트리가 효율적이고, 일반적으로 괜찮은 속도를 보여주는 이진검색을 이용해
이진 트리를 이용하기로 생각한 형태이다
자료구조의 정리판 같은 느낌이다

힙이 어차피 배열로 구현된다

#### algorithm

- it has solution that I didn't think.
- 알고리즘의 유형은 다양하고, 이미 최적의 알고리즘이 있다.
- 그 알고리즘을 생각해내서 만들어내면 좋겠지만 답을 찾아야 한다는 생각때문에
  생각이 막히는 느낌이 들 때가 있다.
- 이 유형은 푸는 방식이 따로 있을건데.. 라는 생각때문에 알고리즘 풀기가 잘
  안된다
- 답을 봐도 풀이가 이해 안되는 경우도 있고, 상세한 설명을 들어야 하는 경우가
  있다.
- 일단 문제를 많이 경험하고, 답을 풀려고 하기보다는 하나씩 접근하고, 30분 정도
  고민해도 답이 안나오면 빨리 풀이를 보는게 좋을 수도 있다.
- algorithm has two grade. one is basic, the other hand is for fun.

#### algorithm 예외 체크

발생 상황이 적은 것 체크. 발생 상황을 한정시킨다
유일하면서 최소 정보를 가진 것으로 정리하기

#### 알고리즘

알고리즘은 어떤 방식으로 풀면 되는지 결과값은 있지만 그 과정을 알고 싶다.
근데 자료구조는 결과가 안나와있는데 특정 상황을 넣으면 뭘 써라고 알려줬으면
좋겠다
자료구조는 인풋값을 내가 가지고 있고, 알고리즘은 인풋값이 방대해서 그런 것 같다

키워드로 링크하는 것을 trie를 만들어 common prefix search라는 알고리즘을 이용해
구현했다고 한다

내 마크다운 링크도 이를 이용할 수 있을 것 같은데
이 방식을 어떻게 찾게 되었을까
그리고 이보다 더 나은 방식이 있는지 찾아보려면 어떻게 해야할까

## Others

#### Golang

[[Golang]]

- array
  - length is static, only one type
- slice
  - length is dynamic
- map

#### Python

[[Python]]

- list []
  - mutable, ordered, can add duplicates, any types
- dictionary {}
  - cannot nested, key set immutable value to hash, key is unique
- tuple ()
  - immutable
- set
  - unordered, unique,

#### Redis

- string
- list
- set
- hash
- sorted set
- bitmap

#### 정렬

삽입정렬은 랜덤배치에 약하다

퀵 정렬에서 피봇 값을 어떻게 설정하느냐에 따라 분할하는 횟수가 달라지기 때문에
최대한 절반에 가까운 분할이 되도록 하면 좋다

- 분할하는 횟수가 많아지면 그만큼 작업시간이 길어진다. 각 부분의 크기가 한
  원소씩만 줄어들게 되면 n 만큼 정렬을 수행해야 되서 분할의 의미가 퇴색된다.

#### 분할정복

언제 분할 정복 사용이 가능한가?

완전 탐색이 필요한 경우 동적계획법을 사용한다

#### 재귀 vs 분할 정복 vs 동적 계획법

재귀는 10가지에서 1가지 씩 적게 하면서 더해가면서 풀이

분할 정복은 반씩 나눠서 풀이 후 결과만 합치기

- 분할 정복에서 분할을 어떻게 하느냐에 따라 중복으로 계산하면서 시간 소모하는
  경우가 있다
  - 그래서 중복되지 않도록 분할한다
- quick sort, merge sort가 대표적인 분할 정복 패러다임 이용 방식

동적 계획법은 분할 정복과 비슷하게 문제를 분할하지만 중복되는 것을 허용하고 이를
저장해두고 사용한다(메모이제이션).

#### algorithm

B+ tree, Red-Black tree
trie
문자열 알고리즘
priority queue

#### linked list

데이터의 변화가 많을 때는 링크드 리스트가 좋다?
딕셔너리와 비교해보면?
순서가 있으면 링크드 리스트가 낫겠다
모든 자료구조는 리스트와 링크드리스트로 구현된다
딕셔너리도 내부는 리스트로 구현되어 있나?
ordered list와 링크드리스트로 구현된다고 한다

해시테이블은 같은 해시값이 있으면 그 안에 리스트로 내용이 들어가고 한 해시값에 여러 내용이 있으면 리스트연산과 똑같은 검색속도를 가지게된다
왜 굳이 해시화해서 넣는거지? 그냥 딕셔너리로 하면 안되나?

아 해시테이블은 공간을 절약하는 것도 신경 쓴 것이다
딕셔너리로 한다면 공간이 무한정 늘어나게 되고
해시테이블은 한정된 공간 안에 효율적으로 골고루 넣어서 찾을 수 있도록 하기 위함이다

#### 인덱스

인덱스는 where절에서 특정 키워드를 검색하려고 할 때 그 키워드를 찾는걸 빠르게
해줘서 사용한다
딕셔너리, 해시테이블 같다

select name from student where number=1
이렇게 검색하면 인덱스가 없으면 student에서 선형으로 number가 1인 것을 찾는데
인덱스를 쓰면 number가 1인 것을 바로 찾을 수 있다

db 인덱스 탐색용으로 B트리가 주로 이용된다
B트리는 바이너리 트리와 다르게
노드의 수를 2개로 제한하지 않고 특정한 m 값을 정해서 만든다
그리고 이 m값을 페이지 캐시의 크기로 한다

일반 검색 시 선형시간이 걸리지만 인덱스를 만들면 로그시간으로 줄어들어 인덱스가
빠른 것이다

B트리를 개선해 B+트리를 이용한다

DB 인덱스를 효과적으로 설정하는 방법 - 고려해야 할 4가지
https://yurimkoo.github.io/db/2020/03/14/db-index.html
[mysql] 인덱스 정리 및 팁
https://jojoldu.tistory.com/243

##### 해시 테이블

해시 테이블이 검색 속도가 O(1)인 이유가 명확하게 설명하기 힘들다.
어레이에서도 인덱스번호로 접근하면 O(1)이 되나?
키값을 찾으면 거기에 바로 접근할 수 있다는 것이라면 맞아야 할 것이다.

메모리에 저장되는건 어차피 똑같은 주소크기를 차지할텐데

맞는 것 같다
대신 어레이의 사이즈를 좀 넉넉하게 하는 것 같다.
그리고 키에 해당하는 값을 아무대나 집어넣으면 공간적으로 비효율적이라서 해시함수를 이용해 특정 공간 안에 모은다. 검색하려면 해시함수를 거쳐서 메모리에 도달한다.
키값이 해시를 통해 인덱스로 변환되는 것인가.
어레이[1] 속도가 더 빠르겠네?
- 그렇다!
- 일반 텍스트를 인덱스화 하기 위해 해싱을 하는 것이고 이 연산 작업 때문에 어레이 속도보다 느리긴 하지만 그래도 효과적으로 되는 것이다

#### 검색 엔진

인덱스로 각 단어를 분리 -> 연결된 단어 검색 불가
구문 쿼리로 단어 간 연결성 검사 -> 동음이의어 등 원하는 것을 정확히 찾았는지 확인 불가
적합성 검사 -> 이를 고도화해야 함

구문쿼리에서 여러 문장을 하나의 키로 하는게 아니라 키는 각 단어로 해놓고 값에다가 위치를 추가해서 계산한다
적합성 검사는 랭킹을 매기는게 아니라 단어 사이의 거리를 구해서 가까운지 확인하는 것이다

랭킹 메기는 방법은
그 페이지가 링크된 횟수를 구해서 점수를 메긴다
단순히 링크된 횟수만 구하면 좋고 나쁘고를 구분 없이 구하게 되어, 링크한 사이트의 링크횟수를 다시 구해서 그 사이트의 신뢰성도 체크한다
구글은 이 방식의 장점을 포함한 무작위 서퍼 알고리즘이라는 것을 기반으로 발전했다

## reference

- https://docs.python.org/3/tutorial/datastructures.html
