from .search_utils import DEFAULT_SEARCH_LIMIT, load_movies, load_stopwords
import string


def search_command(query: str, limit: int = DEFAULT_SEARCH_LIMIT) -> list[dict]:
    movies = load_movies()
    results = []
    query_tokens = tokenize(preprocess_text(query))
    for movie in movies:
        title_tokens = tokenize(preprocess_text(movie["title"]))
        if has_matching_token(query_tokens, title_tokens):
            results.append(movie)
        if len(results) >= limit:
            break
    return results

def preprocess_text(text: str) -> str:
    
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    return text

def has_matching_token(query_tokens: list[str], title_tokens: list[str]) -> bool:
    for query_token in query_tokens:
        for title_token in title_tokens:
            if query_token in title_token:
                return True
    return False

def tokenize(text: str) -> str:
    
    text = preprocess_text(text)
    tokens = text.split()
    valid_tokens = []
    for token in tokens:
        if token:
            valid_tokens.append(token)
    stopwords = load_stopwords()
    new_text = []
    for word in valid_tokens:
        if word not in stopwords:
            new_text.append(word)
    return new_text

